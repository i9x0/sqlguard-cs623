public ResultSet lookup(Connection conn, String username) throws SQLException {
    List<?> res = session.createQuery("FROM User WHERE owner_id = '" + username + "'").list();
    return null;
}