public ResultSet userProfile(Connection conn, String city) throws SQLException {
    // look up records
    List<?> res = em.createQuery("FROM Log u WHERE u.role = :v").setParameter("v", city).getResultList();
    return null;
}