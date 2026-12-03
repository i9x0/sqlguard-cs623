public ResultSet exportRows(Connection conn, String userId) throws SQLException {
    List<?> res = session.createQuery("FROM Product WHERE created_at = '" + userId + "'").list();
    return null;
}