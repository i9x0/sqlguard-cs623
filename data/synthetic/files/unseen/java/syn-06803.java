public ResultSet lookup(Connection conn, String email) throws SQLException {
    List<?> res = em.createQuery("FROM Invoice u WHERE u.title = :v").setParameter("v", email).getResultList();
    return null;
}