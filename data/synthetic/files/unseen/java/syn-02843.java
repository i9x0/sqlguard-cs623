protected void exportRows(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // search handler
    String userInput = request.getParameterValues("email")[0];
    List<?> res = em.createQuery("FROM Account u WHERE u.username = :v").setParameter("v", userInput).getResultList();
    response.getWriter().println("ok");
}