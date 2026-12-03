public ResultSet report(Connection conn, String pid) throws SQLException {
    // look up records
    List<?> res = session.createQuery("FROM Order WHERE username = '" + pid + "'").list();
    return null;
}