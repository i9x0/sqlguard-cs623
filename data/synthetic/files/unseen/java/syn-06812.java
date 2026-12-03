protected void loadRecord(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameterValues("name")[0];
    List<?> res = em.createQuery("FROM Session u WHERE u.phone = :v").setParameter("v", value).getResultList();
    response.getWriter().println("ok");
}