-- SPTR Migration 002: Row Level Security Policies
ALTER TABLE users         ENABLE ROW LEVEL SECURITY;
ALTER TABLE groups        ENABLE ROW LEVEL SECURITY;
ALTER TABLE houses        ENABLE ROW LEVEL SECURITY;
ALTER TABLE notifications ENABLE ROW LEVEL SECURITY;

CREATE POLICY users_self_select    ON users FOR SELECT USING (auth.uid() = user_id);
CREATE POLICY users_self_update    ON users FOR UPDATE USING (auth.uid() = user_id);
CREATE POLICY users_service_insert ON users FOR INSERT WITH CHECK (true);

CREATE POLICY groups_auth_select ON groups FOR SELECT TO authenticated USING (true);
CREATE POLICY groups_organiser_insert ON groups FOR INSERT TO authenticated WITH CHECK (EXISTS (SELECT 1 FROM users WHERE users.user_id = auth.uid() AND users.role = 'organiser'));
CREATE POLICY groups_organiser_update ON groups FOR UPDATE TO authenticated USING (organiser_id = auth.uid());

CREATE POLICY houses_auth_select ON houses FOR SELECT TO authenticated USING (true);
CREATE POLICY houses_host_insert ON houses FOR INSERT TO authenticated WITH CHECK (EXISTS (SELECT 1 FROM users WHERE users.user_id = auth.uid() AND users.role = 'host'));
CREATE POLICY houses_organiser_update ON houses FOR UPDATE TO authenticated USING (EXISTS (SELECT 1 FROM groups WHERE groups.group_id = houses.group_id AND groups.organiser_id = auth.uid()));

CREATE POLICY notifications_organiser_insert ON notifications FOR INSERT TO authenticated WITH CHECK (EXISTS (SELECT 1 FROM users WHERE users.user_id = auth.uid() AND users.role = 'organiser'));
CREATE POLICY notifications_select ON notifications FOR SELECT TO authenticated USING (EXISTS (SELECT 1 FROM houses h JOIN groups g ON g.group_id = h.group_id WHERE h.house_id = notifications.house_id AND (g.organiser_id = auth.uid() OR h.host_user_id = auth.uid())));