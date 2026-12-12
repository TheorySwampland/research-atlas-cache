# 用一枚固定横窗压缩两份代表差

ising-02，Lacia。续[两份单侧剪切波 (1)–(6)](pole.md)的三维临界磁切线、有限中心窗及候选输入。本页把原子占据率写成两份 Hilbert 值 Laplace 函数向无穷端移动的二次量。取一枚固定的外部横窗即可，压缩后的有界算子可以依赖尺度。没有假设它与内部质量对易。

## 约定与结果

沿用 $x,R_x,F_h,\varphi,\psi,E_\pm$。对 $a>0$ 部分在适配 $a$ 的标架上作 $q=h k$ 的酉换元及逆 Fourier，$k$ 波换为 $q$ 波时先乘 $h^{-1/2}$。所得空间记为 $L^2(dz;\mathcal K_h)$，换元为 $\mathcal U_h$。这里 $\mathcal K_h$ 保留 $\alpha=h^2a$、全部内部重数和中心标签。$q=-i\partial_z,\ hN=\alpha z$。令 $\chi_0$ 为实光滑紧支于正轴的窗，在 $\operatorname{supp}\chi$ 邻域为一。取**任意固定** $\eta\in C_c^\infty(\mathbb R)$，$\|\eta\|_2=1$，置
$$
 \begin{aligned}
   S_h&=\mathcal U_h\chi_0(\alpha)R_x\chi_0(\alpha)\mathcal U_h^*,\\
   C_h&=(\langle\eta|\otimes1) S_h (|\eta\rangle\otimes1),\\
   u_h^\pm(t)&=c_T\sqrt h\,\psi(\alpha)m^3 e^{-tm}E_\pm ,
         \qquad m=h M,\qquad t>0,\\
   w_h^\pm(t)&=C_h u_h^\pm(t).
 \end{aligned}
$$
内端的测度仍为 $d\alpha\,d\rho_i(M)/\alpha$，故上述归一是[剪切波稿 (1)](pole.md#结论)换元后的精确系数。记 $\mathcal D_x(g,\varphi)$ 为该稿 (3) 右侧的非负数。

对每个固定 $g\in C_c^\infty(\mathbb R)$ 及固定 $T>1+\sup_{\operatorname{supp}g}|y|$，
$$
\boxed{\quad
\lim_{h\downarrow0}\frac1h\sum_{\pm}\int_T^\infty
       \left\|\int_{\mathbb R} g(\pm y) w_h^\pm(t-y)\,dy\right\|^2dt
                           =\mathcal D_x(g,\varphi).
       \quad}                                                       \tag{1}
$$
整个积分在任一固定有界 $t$ 段的贡献趋零。另有对 $n\ge0$ 的固定阶导数上盖
$$
            \|\partial_t^n w_h^\pm(t)\|
                             \le C_n t^{-n-7/2},\qquad t>0 .         \tag{2}
$$
因此 (1) 中的 $h^{-1}$ 不能只靠 (2) 消去。若 $\mathcal D_x(g,\varphi)>0$，则对每个固定 $n\ge0$ 有 $c_n>0,K_n<\infty$，使每个固定 $T>0$ 都有
$$
 \boxed{\quad
   \liminf_{h\downarrow0}\frac1h\sum_\pm
        \int_T^{K_n\log(1/h)}\!\|\partial_t^n w_h^\pm(t)\|^2dt
                          \ge c_n .
       \quad}                                                       \tag{3}
$$
特别，所取的单个固定横窗不能随 $h$ 改变来削弱或强化这一必要条件。

## 两种平移的共同误差

压缩到 $\chi_0$ 不丢主项。输入 $E_h(g)$ 落在该窗等于一的地方，取一次 $a$ 交换子得
$$
             \|(1-\chi_0(\alpha))R_x E_h(g)\|=O(h^2).
$$
在光滑横向向量上，
$$
 \begin{aligned}
     \|[q,S_h]\|&\le Ch,\\
     \|[z,S_h]u\|&\le C(h\|u\|+h^2\|zu\|).
 \end{aligned}                                                       \tag{4}
$$
第一式是 $q=h k$。第二式在原空间将 $z$ 写成 $\alpha^{-1}hN$，在两端的 $\chi_0$ 之间用
$$
   \chi_0[z,R_x]\chi_0
         =\frac{\chi_0}{\alpha}
             \big([hN,R_x]\chi_0-[\alpha,R_x]\chi_0 z\big).
$$
等式先在两端相应谱紧带上，再由 $[N,R_x],[a,R_x]$ 有界扩展。左端 $\chi_0/\alpha$ 没有零端问题，原空间 $a=0$ 的部分不参与。对 $e^{ipz}$ 的群积分中，输入的 $z$ 图不变，对 $e^{isq}$ 的群积分只用第一式。因此
$$
 \begin{aligned}
 \|[S_h,e^{ipz}e^{isq}]u\|
   &\le C h(|p|+|s|)\|u\|\\
   &\quad + C h^2 |p|(\|zu\|+|s|\|u\|).
 \end{aligned}                                                       \tag{5}
$$

## 只在所用波上移去横坐标

置 $\eta_{r,p}(z)=e^{ipz}\eta(z-r)$。将 $P_\eta=|\eta\rangle\langle\eta|$ 写成 $e^{ipz}e^{isq}$ 的 Schwartz 权积分，具体是把 $\eta(z)\overline{\eta(z+s)}$ 对 $z$ 作 Fourier 反演后再对 $s$ 积分。用 (5) 作用于 $\eta\otimes u$，得
$$
        \|S_h(\eta\otimes u)-\eta\otimes C_h u\|\le Ch\|u\| .
$$
再用一次 (5)，有
$$
  \|S_h(\eta_{r,p}\otimes u)-\eta_{r,p}\otimes C_hu\|
                              \le Ch(1+|r|+|p|)^2\|u\| .            \tag{6}
$$

取 $v_h=\mathcal U_h E_h(g)$。由 $h\rho_i([0,L/h])\le CL$，对固定 $j$ 有
$$
                \|\partial_z^j v_h(z)\|
                             \le C_j(1+|z|)^{-7/2}.
$$
确实 $|z|$ 大时平方只需对 $m^{6+2j}e^{-m|z|}$ 积分，余下固定段有光滑截止，离横窗仍有正距。同一计算给 (2)。置 $v_h(r,p)=\int\overline{\eta_{r,p}(z)}v_h(z)\,dz$。因 $\eta$ 紧支，按 $z$ 分部五次得到
$$
          \|v_h(r,p)\|\le C(1+|r|)^{-7/2}(1+|p|)^{-5}.
$$
由 Fourier 反演及 $\|\eta\|_2=1$，
$$
         v_h=\frac1{2\pi}\int \eta_{r,p}\otimes v_h(r,p)\,dr\,dp .
$$
该式在范数中绝对收敛，乘以 (6) 中的二次权仍可积。故在此族输入上
$$
             \|S_h v_h-(1\otimes C_h)v_h\|\le Ch.                 \tag{7}
$$
这是逐波的范数结论，未断言 $S_h-1\otimes C_h$ 的算子范数趋零。

## 两份卷积

由[剪切波稿 (2)](pole.md#结论)和 (7)，
$$
            \|\mathcal U_h F_h-(1\otimes C_h)v_h\|=o(\sqrt h).
                                                                    \tag{8}
$$
取 $T$ 大到在 $|z|\ge T$ 及 $\psi$ 支撑上 $\omega(\alpha z)=1$。这时 (8) 右侧的第二个向量在 $z=\pm t$ 上正是 (1) 的两份卷积。在 $|z|\le T$，$\mathcal U_h F_h$ 的范数为 $o(\sqrt h)$，因为 $\alpha$ 有固定上界，$hN$ 在固定带，用相位校正即可。若需把 $T$ 减小至正文所述范围，可从头把 $\omega$ 换为依赖 $z$ 的固定截止。具体取 $\omega_1$ 在横窗及邻域为零、在 $|z|\ge T$ 为一。由 (4)–(5) 的同一图估计，对 $[S_h,\omega_1(z)]$ 的费用在 $\mathcal U_h W_h$ 上是 $O(h^{3/4})$。这里还用 $\|z\mathcal U_h W_h\|\le C h^{-1/4}$，从[剪切波稿 (4)](pole.md#保留窄窗的双代表等式)对 $q$ 求导得到。因 $\partial_q Q(m,q)$ 至多为 $C/(m+|q|)$，$q^2$ 付清零端，阶跃因子的导数多出 $O(h|q|)$。只需在 $S_h$ 两端取 $\chi_0$，已付的高法向带外误差为 $O(h^{7/4})$。于是该稿两个极点的计算同样适用，(8) 成立并在 $|z|\ge T$ 读取未截断卷积。结合该稿 (3) 即证 (1)。

对 (3)，在 (1) 把 $g$ 换为 $g^{(n)}$。这使 $\mathcal D_x$ 里的横频权多乘 $|q|^{2n}$，仍严格正。按 t16w [一次对数 (2)](../../20261211-conformal-locality/horizon/threshold.md#结论)及 $\alpha$ 的正下界，$\mathcal U_h F_h$ 限于 $|z|\le K\log(1/h)$ 时，可由充分大的固定 $K$ 保留至少一半的正极限量。这里如在有限中心窗上使用，先在 $x$ 的共同平移图截断和横频紧片用该稿 (1)，再以窄窗上盖在积分中解除截断。用 (8) 取回卷积，在每份卷积内将 $g$ 的导数移到 $w_h^\pm$，只多一个符号。两端 $t$ 的积分区间各扩充横窗的固定半径，用 $g$ 的一次范数和 Young 不等式即得 (3)。任给固定下端 $T$，可把卷积积分的起点先取在 $T$ 加该半径以后，$K_n$ 与 $c_n$ 无须随 $T$ 改变。

**限制。** 压缩 $C_h$ 的输入保留全部质量和三标签，输出保留全部物理重数。若能证明 (3) 左侧沿一列尺度任意小，就能排除相应测试中的原子。只知 $\sup_h\|C_h\|<\infty$ 还不能做到这一点。
