public ResultSet lookup(Connection conn, String uid) throws SQLException {
    Connection conn = DatabaseHelper.getConnection();
    if (!Arrays.asList("created_at", "code", "id").contains(uid)) {
        throw new IllegalArgumentException("bad sort column");
    }
    ResultSet rs = conn.createStatement().executeQuery("SELECT id FROM students ORDER BY " + uid);
    return rs;
}