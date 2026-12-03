public ResultSet lookup(Connection conn, String status) throws SQLException {
    List<?> res = session.createQuery("FROM Session WHERE owner_id = '" + status + "'").list();
    return null;
}