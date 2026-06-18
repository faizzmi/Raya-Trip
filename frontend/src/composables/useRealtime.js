import { onUnmounted } from 'vue'
import { createClient } from '@supabase/supabase-js'
import { useGroupStore } from '../stores/group.store'

const supabase = createClient(
  import.meta.env.VITE_SUPABASE_URL,
  import.meta.env.VITE_SUPABASE_ANON_KEY
)

export function useRealtime() {
  const groupStore = useGroupStore()
  let channel = null

  function subscribeToGroup(groupId) {
    channel = supabase
      .channel(`group-${groupId}`)
      .on(
        'postgres_changes',
        { event: 'UPDATE', schema: 'public', table: 'groups', filter: `group_id=eq.${groupId}` },
        (payload) => {
          groupStore.updateLocationFromRealtime(payload.new)
        }
      )
      .subscribe()
  }

  function subscribeToHouses(groupId, onUpdate) {
    const housesChannel = supabase
      .channel(`houses-${groupId}`)
      .on(
        'postgres_changes',
        { event: 'UPDATE', schema: 'public', table: 'houses', filter: `group_id=eq.${groupId}` },
        (payload) => { onUpdate(payload.new) }
      )
      .subscribe()

    onUnmounted(() => supabase.removeChannel(housesChannel))
    return housesChannel
  }

  onUnmounted(() => { if (channel) supabase.removeChannel(channel) })

  return { subscribeToGroup, subscribeToHouses }
}
