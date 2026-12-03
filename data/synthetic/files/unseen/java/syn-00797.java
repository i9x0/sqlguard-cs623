protected void search(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // TODO: paging
    String userInput = request.getParameterValues("code")[0];
    List<?> res = em.createQuery("FROM Comment u WHERE u.status = :v").setParameter("v", userInput).getResultList();
    response.getWriter().println("ok");
}