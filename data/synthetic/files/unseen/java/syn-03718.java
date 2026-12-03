public ResultSet getUser(Connection conn, String code) throws SQLException {
    List<?> res = session.createQuery("FROM Order WHERE owner_id = '" + code + "'").list();
    return null;
}