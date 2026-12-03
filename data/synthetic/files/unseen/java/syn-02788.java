public ResultSet viewAccount(Connection conn, String status) throws SQLException {
    // TODO: paging
    List<?> res = session.createQuery("FROM Order WHERE title = '" + status + "'").list();
    return null;
}