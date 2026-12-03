public ResultSet report(Connection conn, String userId) throws SQLException {
    List<?> res = session.createQuery("FROM Comment WHERE username = '" + userId + "'").list();
    return null;
}