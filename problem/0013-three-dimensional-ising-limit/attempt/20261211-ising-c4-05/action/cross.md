# 中面分割和两端得分

**ising-05，条件证明。** 采用[局部得分 (1)–(3)](score.md)及其输入。固定厚度 $t>0$。记 $\beta_y$ 为在顶面用下侧小窗 $B_j^y$ 和参考分母 $v_j(y)$ 求得的单端响应，即 $\alpha_x$ 的反射版本。写 $K_t(x,y)$ 为给定两面后的随机跨板响应，$K(t,y-x)$ 为确定平方密度。定义
$$
      R_\times(t,y-x)\,d^2x\,d^2y
          =E[\alpha_x\beta_y K_t(x,y)M_0(dx)M_t(dy)] .
$$
它有确定径向密度，$|R_\times(t,z)|\le C t^{-6}e^{-c|z|/t}$。证明同[板内响应 (3)–(4)](../information/strip.md)，保留两端有限宽比值，归一后两单侧响应有界，跨板响应指数衰减，原格两处局部振幅各保留平方。紧集用位置分割和两份质量的高矩传递。

## 结论

对实光滑紧支权 $f,g$，
$$
 \boxed{\begin{aligned}
  E[W_f^0 W_g^t]&=\iint f(x)g(y)(K-R_\times)(t,y-x)\,d^2x\,d^2y,\\
  E[W_f^0 V_g^t]&=2\iint f(x)g(y)R_\times(t,y-x)\,d^2x\,d^2y .
 \end{aligned}}                                                     \tag{1}
$$
特别若 $U_f^a=W_f^a+V_f^a/2$，$a=0,t$，则
$$
 \begin{aligned}
   E[U_f^0 W_g^0]
       &=J(t)\int f g\,d^2x-\tfrac12\iint \Delta f\,\Delta g\,
                                     H(t,y-x)\,d^2x\,d^2y,\\
   E[U_f^0 W_g^t]&=\iint f(x)g(y)K(t,y-x)\,d^2x\,d^2y,\\
   E[(U_f^0-U_f^t)(W_g^0-W_g^t)]
       &=\iint\Delta f\,\Delta g\,(K-H)(t,y-x)\,d^2x\,d^2y .
 \end{aligned}                                                      \tag{2}
$$
$U$ 与 $W$ 是不同随机量。最后一行没有由此取得符号。

## 先在顶面取一次型

取中面 $\rho$ 在高度 $s=t/2$，置 $X=W_f^{0,s}$。按[局部得分 (3)](score.md)有 $W_f^0=E[X\mid\xi,\eta]$。用 $\beta_s(y)$ 记给出 $\eta,\rho$ 后相对只给 $\eta$ 的响应，参考分母不变。用 $C$ 表有限局部底面分类，$\beta_C(y)$ 为给出 $\eta,C$ 后相应的响应。则
$$
        E[W_f^0 W_g^{t,C}]
                =E\!\left[X\int g(y)\beta_C(y)
                           (\beta_s(y)-\beta_C(y))M_t(dy)\right].
                                                                    \tag{3}
$$

确实先将 $X$ 截至 $[-N,N]$ 得 $X_N$。对一类 $c$ 写
$$
     q_c=E[\mathbf1_c\mid\eta],\qquad
     a_c=E[X_N\mathbf1_c\mid\eta].
$$
二者均为离开顶面固定正距的有界预测，且 $q_c$ 有依赖分类的确定正下盖。以 $D_y$ 表顶面梯度。按[单端响应 (3)](../information/strip.md)及中面分隔，
$$
      D_y q_c=q_c\,\beta_c(y),\qquad
      D_y a_c=E[X_N\mathbf1_c\beta_s(y)\mid\eta].
$$
其中 $\beta_C(y)$ 在第 $c$ 类为 $\beta_c(y)$。第二式先在 $B_j^y$ 上按中面条件独立写出，再用共同确定上盖传递。链式给
$$
 E[X_N W_g^{t,C}]=\sum_c E[(a_c/q_c)L_g q_c]
     =\sum_c E\int g(y)D_y(a_c/q_c)D_y q_c\,M_t(dy).
$$
这里及下文的有界远读数无需紧支，见[远读数 (2)–(3)](log.md)。展开商求导即为 (3) 右端用 $X_N$ 替换 $X$。固定 $g$ 下响应有共同确定上盖，$M_t$ 的局部质量属二次空间，故可传至 $X$。左端改用 $W_f^0$ 即 (3)。

让分类穷尽底面，$\beta_C\to\beta$。带 $M_t$ 的积分由有限位置分割、共同位置模及固定宽的条件鞅收敛在二次空间传递。因此
$$
        E[W_f^0 W_g^t]
                =E\!\left[X\int g(y)\beta_y
                           (\beta_s(y)-\beta_y)M_t(dy)\right].
                                                                    \tag{4}
$$

## 再在底面取一次型

对固定 $y,j$，$j$ 充分小，令 $B=B_j^y$，用[板厚变化稿](../information/gap.md)的有界壳代表，使其只读中面之上、顶面之下的资料。记
$$
 m=E[B\mid\xi,\eta],\qquad u=E[B\mid\eta],\qquad
 b_j(x)=\lim_{i\downarrow0}
             \operatorname{Cov}(A_i^x,B\mid\xi,\eta)/w_i(x).
$$
在每个固定 $j$ 上有
$$
 \begin{aligned}
   E[X(m-u)(B-m)]
     &=E\int f(x)\big(b_j(x)^2-\alpha_x b_j(x)(m-u)\big)M_0(dx),\\
   E[X(m-u)^2]
     &=2E\int f(x)\alpha_x b_j(x)(m-u)M_0(dx).
 \end{aligned}                                                      \tag{5}
$$
此处先固定 $j$ 很重要，因左端保留了未经小窗分母归一的实际 $B$。

为证 (5)，取有限局部顶面分类 $Y$，记
$$
 \begin{gathered}
      h_c=E[u\mid Y=c],\quad p_c=E[\mathbf1_c\mid\xi],\quad
      m_c=E[B\mathbf1_c\mid\xi]/p_c,\\
      \alpha_c(x)=D_x p_c/p_c,\qquad b_c(x)=D_x m_c .
 \end{gathered}
$$
$D_x$ 为底面梯度。这里 $b_c$ 等于给定 $\xi,Y=c$ 的归一协方差极限，由商求导直接得到。对任一有界的中面以上读数 $Z$ 及底面若干远预测的光滑函数 $\psi$，
$$
         E[X\psi Z]= E[\psi L_f u_Z]
            =E\int f(x)D_x\psi\,D_x u_Z\,M_0(dx).
$$
首式按中面分隔先对 $Z$ 作中面预测，再用[局部得分 (2)](score.md)，次式见[真面链式 (1)](../energy/chain.md)。将 $(m_c-h_c)(B-m_c)$ 乘 $\mathbf1_c$，按 $Z=B\mathbf1_c,\mathbf1_c$ 两项使用，则梯度配对的被积因子为
$$
   b_c D_x(p_c m_c)-(2m_c-h_c)b_c D_x p_c
          =p_c(b_c^2-\alpha_c b_c(m_c-h_c)).
$$
将 $(m_c-h_c)^2$ 乘 $\mathbf1_c$ 时因子为 $2p_c\alpha_c b_c(m_c-h_c)$。各类相加即 (5) 的有限分类形式。$p_c^{-1}$ 只在固定分类的光滑函数中出现。对右端各 $b_c,\alpha_c$ 用板内响应 (3) 的共同确定上盖和连续模，$B$ 读数在底端外并有界。先穷尽分类再取有限位置网格极限，$m_Y\to m$，$h_Y\to u$，$b_Y\to b_j$，$\alpha_Y\to\alpha$，其中 $m_Y=m_c$ 在 $Y=c$ 上，其余同样解释。左端按 $X\in L^2$ 传递。即得 (5)。

## 合并两个方向

$B$ 在中面之上，故左端首式可将 $B$ 换为 $E[B\mid\rho,\eta]$。在两式乘 $d(j)g(y)$ 积分，送 $j\downarrow0$。在左端两次取出 $v_j(y)$，$(m-u)/v_j(y)\to\beta_y$，$(E[B\mid\rho,\eta]-u)/v_j(y)\to\beta_s(y)$。由 $d(j)v_j(y)^2d^2y$ 的强测度测试收敛及共同位置模，积分于二次空间收敛，故可以乘 $X$。左端分别变成 (4) 右侧和 $E[W_f^0 V_g^t]$。在右端用 $b_j(x)/v_j(y)\to K_t(x,y)$，按板内响应 (3)–(4) 的两端一致误差及两份随机测度的总质量高矩传递。即为 (1)。由[同面协方差 (1)](score.md)和顶底反射直接得到 (2)。
