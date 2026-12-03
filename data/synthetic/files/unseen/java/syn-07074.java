public ResultSet search(Connection conn, String name) throws SQLException {
    // fetch rows
    List<?> res = session.createQuery("FROM Course WHERE email = '" + name + "'").list();
    return null;
}