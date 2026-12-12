# 可预先指定的多档尺度

**候选条件证明，ising-05。** 加强[多档 (1)](singular.md)的选档范围，代价是只保留均方误差。用[阶梯壁 (2)–(4)](terrace.md)、[一档 (2)–(3)](read.md)、[薄洞 (3)](insert.md)及其上游。仍用 $q_Z,\nu_Z^u,S_s,\mathcal E$ 的原记号。常数可依赖固定模板 $v$ 和统一输入。对 $v$ 在共同有界 Lipschitz 球时常数一致。

## 结论

给定 Lipschitz 壁 $u_0$、其在 $\mathcal E$ 内的邻域 $\mathcal O$、$0<\epsilon<1/4$ 和正整数 $n$。写 $M_0=\operatorname{Lip}(u_0)$。可以指定
$$
    L\le C\epsilon^{-C},\qquad
    D=C\big[\log(2+M_0)+n\log(2/\epsilon)\big]
$$
及首档上限 $s_*>0$。任意预先给定
$$
         0<s_1<s_*,\qquad 0<s_{j+1}\le e^{-D}s_j
$$
都有 Lipschitz 壁 $w\in\mathcal O$ 和连续 $W$，对全部 $Z$ 满足
$$
       \boxed{\qquad
          \int\left|W-\frac1n\sum_{j=1}^n q_{S_{s_j}Z}\right|^2
                  d\nu_Z^w
                       \le C(\epsilon+L^2/n).
       \qquad}                                                      \tag{1}
$$
这里 $s_*$ 可以依赖一切初始参数和 $\mathcal O$，$D$ 不依赖 $s_*$。主要用途为先在同一条轨道上任选一批相隔对数距离 $D$ 的时刻，再将整批一起移到充分小尺度。

## 平片读旧窗

令 $U$ 为[阶梯壁](terrace.md)中的一张连续过渡壁，网格边长 $d$，过渡宽度 $\eta d$。给定 $0<\xi<1/4$。可以取 $\eta=c\xi^C$ 以及 $h_0=c\xi^C$，使
$$
       \left|\int g\,d(\nu_Z^u-\nu_Z^U)\right|\le\xi
  \quad\left(
     \|u-U\|_\infty\le h_0 d,\quad
     0\le g\le1,\quad d\operatorname{Lip}(g)\le h_0
       \right).                                                    \tag{2}
$$
两处 $c,C$ 可不同。$U$ 的 Lipschitz 常数不进入此界。

先选 $\eta$ 使 $\nu_Z^U(\Gamma_{3\eta d})\le\xi/20$。在距网格线 $2\eta d$ 外的平片用边长 $\tau d$ 的小格 $R$，只取完全落在开平片内的整格，$\tau\ll\eta$ 可取整数倒数。漏掉的部分都在 $\Gamma_{3\eta d}$。取 $g_R=\inf_R g$，取连续 $0\le a_R\le1$ 支在 $R$ 内，在同心边长 $(1-\kappa)\tau d$ 的小方片为一。令 $G=\sum g_R a_R\le g$，$h=\rho\tau d$。支撑性和容量对一致范数的 $c_0$-Lipschitz 性给
$$
   \int g\,d\nu_Z^u\ge
      \frac{\mathcal C_Z(U)-\mathcal C_Z(U-hG)}{c_0h}
                           -2h_0 d/h .
$$
同时降低的损失按次模性至少为各格单独降低的损失之和。对单格用[平片 (4)](terrace.md)，在平壁上只计内方片降低 $h g_R$ 的损失。由[薄洞 (3)](insert.md)及[密度 (3)](terrace.md)，得到
$$
 \frac{\mathcal C_Z(U)-\mathcal C_Z(U-hG)}{c_0h}
 \ge \big[1-C\big(\kappa+(\tau/\eta)^\beta+
                             \rho\log(2/\rho)\big)\big]
                                  \sum_R g_R \nu_Z^U(R).
$$
薄洞估计可先在格上用内接小方片，故无需对不连续改动取导数。取 $\kappa,\tau,\rho,h_0$ 各为适当的小常数乘 $\xi$ 的固定正幂，按先后使总损失小于 $\xi$。再用 $1-g$ 得 (2)。

## 一档的误差

有整数 $m,L\le C\epsilon^{-C}$ 和正数 $\eta,\theta\ge c\epsilon^C$，均充分小或充分大如以下证明。对任一上述过渡壁 $U$，若 $s\le\theta d$，可像[一档稿](read.md)取 $f$、中间壁 $w'$，使
$$
       \operatorname{Lip}(f)\le C_v/s,\quad
       0\le f\le1,\quad
       \|w'-U\|_\infty\le s,\quad
       \operatorname{Lip}(w'-U)\le C_v .
$$
即使另用一张终壁 $w$，只要 $\|w-w'\|_\infty\le\theta s$，都有
$$
 \boxed{\quad
      \left|\int g(L^2 f-q_{S_sZ})\,d\nu_Z^w\right|
        \le \epsilon\left(\int g\,d\nu_Z^w+L^{-2}\right),
       \qquad 0\le g\le1,\quad d\operatorname{Lip}(g)\le\theta .
      \quad}                                                       \tag{3}
$$

先定 $m,L$ 使[一档 (3)](read.md)平均后的相对系数误差 $C(m^{-1}+mL^{-\beta})\le\epsilon/10$。令 $\xi=c\epsilon/L^2$，小常数最后按统一上盖选。采用 (2) 的 $\eta,h_0$。把网点按每边 $m$ 个一组，组成边长 $mLs$ 的大方片，片中每个振幅各用 $m$ 遍。用平面方格剖分每个旧网格的内部，只保留距旧网格线 $2\eta d$ 外的完整大方片，边缘可留一整排空白。使 $mLs\ll\eta d$，漏掉的仍在 $\Gamma_{3\eta d}$。各大方片贴邻时中心仍隔 $Ls$，可在每个旧网格内用同一方格平移。按[一档稿](read.md)定义 $v_a,\lambda_k,w',f$。

写 $G=\sum_a g(a)v_a$，则 $\|G-g f\|_\infty\le s\operatorname{Lip}(g)$。在 $w$ 上用 $\pm\varsigma(s/m)G$ 的割线夹住 $\varsigma\int G\,d\nu_Z^w$，以 $w'$ 代 $w$，两个割线在乘 $L^2$ 后各付至多 $2mL^2\theta$。这是整批只付一次的一致误差。随后逐点加总割线。单点只改变振幅 $g(a)/m$，按凸性，向右的增量至多为完整右增量的 $g(a)$ 倍，向左的损失至少为完整左损失的 $g(a)$ 倍。其它点可已改变，仍在本点平片外，改动至多 $2s$。因而[一档 (3)](read.md)的两侧仍可乘 $g(a)$ 后求和，上下误差均带 $g(a)$。

在每个完整大方片内，标定 $A_Z(U,\cdot)$ 的相对振幅至多 $C(mLs/(\eta d))^\beta$。这是[平片 (3)](terrace.md)证明中的正窗式，取方片内任一点为中心，另以窗缩到第二点即可。故各类振幅在该大方片内的加权平均可以用相同的 $\int g\,d\nu_Z^U$ 局部值，误差求和至多
$$
         C\big[(mLs/(\eta d))^\beta+
                        mLs\operatorname{Lip}(g)+\xi\big].
$$
确实每类占总点数的 $1/m$，用常值替代 $A,g$ 后是精确的等面积求和，剩余边带用 (2) 前的质量界。各类弦斜率一致有界。使 $2\theta\le h_0$，并取 $\theta$ 为进一步小的固定常数乘 $\epsilon$ 的正幂，使除固有系数误差外上述各项及 $L^2s\operatorname{Lip}(g)$ 均为 $O(\xi)$。用 (2) 将 $\int g\,d\nu_Z^U$ 换成 $\int g\,d\nu_Z^w$，最后取 $c$ 足够小即得 (3)。先固定 $m,L$ 再取 $\xi$ 使得固有系数误差仅乘旧窗质量，避免把它再乘 $L^2$。

## 串接

设 $w_0=u_0$。第 $j$ 步对 $w_{j-1}$ 取格心阶梯再在 $\eta d_j$ 内卷积，得过渡壁 $U_j$，应用 (3) 取 $w_j=w'$ 与 $f_j=f$。由[一档稿](read.md)的卷积估计，
$$
       1+\operatorname{Lip}(w_j)
                 \le (1+M_0)(C_v/\eta)^j\le M,
       \quad M=(1+M_0)(C_v/\eta)^n,\quad C_v\ge2 .
$$
首个 $d_1$ 可任意小，随后取 $s_*<\theta d_1$。对 $j\ge2$ 取整数倒数
$$
                  d_j\asymp c_v\theta s_{j-1}/M
$$
且不超过右侧。于是每一步都满足 $d_j\operatorname{Lip}(f_i)\le\theta$ 对 $i<j$，还满足 $s_j\le\theta d_j$，只需 $e^{-D}\le c'_v\theta^2/M$。这可用结论中的 $D$。另有
$$
      \|w_j-w_{j-1}\|_\infty
          \le C M d_j+s_j\le(\theta/4)s_{j-1}\qquad(j\ge2).
$$
故 $w=w_n$ 对每个 $w_j$ 都满足 (3) 的终壁误差。$w$ 的 Lipschitz 界在所有几何选取前已固定，与 $u_0$ 的一致距离可用 $d_1$ 压至任意小，所以两种空间中都能保证 $w\in\mathcal O$。

在 $\nu_Z^w$ 下写 $Y_j=L^2 f_j$，$q_j=q_{S_{s_j}Z}$。代 $g=1$，得 $E Y_j=q_j+O(\epsilon)$ 且 $E Y_j^2\le L^2 E Y_j\le C L^2$。代 $g=f_i$，得 $|E[Y_i(Y_j-q_j)]|\le C\epsilon$ 对 $i<j$。故 $W=\sum_j Y_j/n$ 直接展开平方即得 (1)。
