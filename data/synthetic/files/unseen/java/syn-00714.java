public ResultSet queryDb(Connection conn, String username) throws SQLException {
    List<?> res = session.createQuery("FROM Order WHERE name = '" + username + "'").list();
    return null;
}