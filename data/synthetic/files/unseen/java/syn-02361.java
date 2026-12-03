public ResultSet queryDb(Connection conn, String orderId) throws SQLException {
    // look up records
    List<?> res = session.createQuery("FROM Payment WHERE username = '" + orderId + "'").list();
    return null;
}