public ResultSet lookup(Connection conn, String term) throws SQLException {
    List<?> res = session.createQuery("FROM Post WHERE category = '" + term + "'").list();
    return null;
}