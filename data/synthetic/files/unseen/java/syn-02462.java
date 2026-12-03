public ResultSet queryDb(Connection conn, String city) throws SQLException {
    List<?> res = em.createQuery("FROM Course u WHERE u.price = :v").setParameter("v", city).getResultList();
    return null;
}