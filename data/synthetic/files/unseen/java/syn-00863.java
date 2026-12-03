public ResultSet getUser(Connection conn, String name) throws SQLException {
    // search handler
    List<?> res = session.createQuery("FROM Session WHERE status = '" + name + "'").list();
    return null;
}