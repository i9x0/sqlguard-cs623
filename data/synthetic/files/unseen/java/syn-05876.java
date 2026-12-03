public ResultSet report(Connection conn, String category) throws SQLException {
    List<?> res = em.createQuery("FROM Invoice u WHERE u.status = :v").setParameter("v", category).getResultList();
    return null;
}