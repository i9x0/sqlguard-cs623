public ResultSet getUser(Connection conn, String category) throws SQLException {
    List<?> res = em.createQuery("FROM Course u WHERE u.price = :v").setParameter("v", category).getResultList();
    return null;
}