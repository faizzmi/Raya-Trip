-- SPTR Migration 001: Create Tables
CREATE TABLE IF NOT EXISTS users (
    user_id           UUID         PRIMARY KEY DEFAULT gen_random_uuid(),
    name              VARCHAR(100) NOT NULL,
    phone             VARCHAR(20)  UNIQUE NOT NULL,
    role              TEXT         NOT NULL CHECK (role IN ('organiser', 'jemaah', 'host')),
    push_subscription JSONB        DEFAULT NULL,
    group_id          UUID         DEFAULT NULL,
    created_at        TIMESTAMPTZ  DEFAULT NOW()
);
CREATE TABLE IF NOT EXISTS groups (
    group_id     UUID         PRIMARY KEY DEFAULT gen_random_uuid(),
    name         VARCHAR(100) NOT NULL,
    organiser_id UUID         NOT NULL REFERENCES users(user_id) ON DELETE CASCADE,
    event_date   DATE         NOT NULL,
    status       TEXT         DEFAULT 'active' CHECK (status IN ('active', 'completed')),
    current_lat  DECIMAL(9,6) DEFAULT NULL,
    current_lng  DECIMAL(9,6) DEFAULT NULL,
    updated_at   TIMESTAMPTZ  DEFAULT NOW()
);
ALTER TABLE users ADD CONSTRAINT fk_users_group FOREIGN KEY (group_id) REFERENCES groups(group_id) ON DELETE SET NULL;
CREATE TABLE IF NOT EXISTS houses (
    house_id     UUID         PRIMARY KEY DEFAULT gen_random_uuid(),
    host_user_id UUID         NOT NULL REFERENCES users(user_id) ON DELETE CASCADE,
    group_id     UUID         NOT NULL REFERENCES groups(group_id) ON DELETE CASCADE,
    address      TEXT         NOT NULL,
    lat          DECIMAL(9,6) NOT NULL,
    lng          DECIMAL(9,6) NOT NULL,
    status       TEXT         DEFAULT 'waiting' CHECK (status IN ('waiting', 'current', 'done', 'skipped')),
    visit_order  INTEGER      DEFAULT NULL,
    created_at   TIMESTAMPTZ  DEFAULT NOW()
);
CREATE TABLE IF NOT EXISTS notifications (
    notif_id UUID        PRIMARY KEY DEFAULT gen_random_uuid(),
    house_id UUID        REFERENCES houses(house_id) ON DELETE SET NULL,
    group_id UUID        REFERENCES groups(group_id) ON DELETE SET NULL,
    sent_at  TIMESTAMPTZ DEFAULT NOW(),
    method   TEXT        DEFAULT 'webpush',
    status   TEXT        DEFAULT 'pending' CHECK (status IN ('pending', 'sent', 'failed', 'no_subscription'))
);
CREATE INDEX IF NOT EXISTS idx_houses_group_id     ON houses(group_id);
CREATE INDEX IF NOT EXISTS idx_houses_status       ON houses(status);
CREATE INDEX IF NOT EXISTS idx_groups_organiser    ON groups(organiser_id);
CREATE INDEX IF NOT EXISTS idx_notifications_house ON notifications(house_id);