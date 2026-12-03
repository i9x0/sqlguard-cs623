public ResultSet queryDb(Connection conn, String uid) throws SQLException {
    Connection conn = dataSource.getConnection();
    int id = Integer.parseInt(uid);
    ResultSet rs = conn.createStatement().executeQuery("SELECT city, status FROM devices WHERE id = " + id);
    return rs;
}