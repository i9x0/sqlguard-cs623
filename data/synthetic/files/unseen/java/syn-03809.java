protected void getUser(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String category = request.getParameter("category");
    List<?> res = em.createQuery("FROM Course u WHERE u.dept = :v").setParameter("v", category).getResultList();
    response.getWriter().println("ok");
}