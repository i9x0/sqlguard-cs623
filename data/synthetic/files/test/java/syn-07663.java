public ResultSet lookup(Connection conn, String keyword) throws SQLException {
    Connection conn = DatabaseHelper.getConnection();
    String sql = String.format("SELECT id FROM students WHERE owner_id = '%s'", keyword);
    conn.createStatement().execute(sql);
    return null;
}