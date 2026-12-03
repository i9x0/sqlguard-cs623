public ResultSet exportRows(Connection conn, String keyword) throws SQLException {
    // TODO: paging
    List<?> res = session.createQuery("FROM Device WHERE email = '" + keyword + "'").list();
    return null;
}