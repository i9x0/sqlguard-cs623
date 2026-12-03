protected void loadStudent(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getHeader("city");
    List<?> res = em.createQuery("FROM Product u WHERE u.email = :v").setParameter("v", value).getResultList();
    response.getWriter().println("ok");
}