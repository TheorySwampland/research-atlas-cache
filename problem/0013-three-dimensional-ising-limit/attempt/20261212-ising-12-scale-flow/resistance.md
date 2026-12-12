# 磁系数的径向能量与倒数积分

Lacia，ising-12。固定每一实际切线 $X$，用本端[长度纤维 (1)](fiber.md)、[有限自旋降阶 (1)–(6)](cone/ladder.md)、t16w [整数速度 (3)](../20261211-conformal-locality/horizon/integer.md)及其各自未形式核验的候选输入。使用真实单磁余弦支撑和 $h(t)^2\asymp\|\mathbf1_{M\le t}\Phi\|^2$。向量 $\Phi$ 写在零自旋磁嵌入内，只有加窗后才作为普通向量。

## 径向能量

对 $j\ge 1$ 令 $L_j=M\sqrt{1-S^2/j^2}$ 取在 $|S|\le j$ 上，$d_j=T_j-X_j^2/j^2$。$j=0$ 时取 $L_0=M$、$d_0=T_0$。定义非负密度
$$
            \rho_j(r)=\frac{d}{dr}\|P_{r,j}\sqrt{d_j}\,z_{R,j}\|^2
                    \qquad(0<r<R).
$$
由长度纤维 (1) 有此绝对连续性，$R$ 越过紧段后定义相容。对 $j>0$，$d_j$ 在 $|X_j|=j\sqrt{T_j}$ 处为零。以下结论因此无需最高整数角速度的贡献。

对任意紧支复窗 $\varphi$，置 $f(s)=\int_s^\infty\varphi(r)dr$。则
$$
   \boxed{\begin{aligned}
       \left\|L_j\int_0^\infty \varphi(r)z_{r,j}\,dr\right\|^2
                                &=\int_0^\infty|\varphi|^2\rho_j\,dr,\\
       \int_0^\infty\frac{|\langle g,z_{r,j}\rangle|^2}{\rho_j(r)}\,dr
                                &\le\|L_j^{-1}g\|^2 .
   \end{aligned}}                                                    \tag{1}
$$
第一式用有界 Borel 窗，第二式用低带 $g\in\operatorname{Dom} L_j^{-1}$，其中低带为 $|S|<j$，$j=0$ 时为零行。倒数在正数除零时读为无穷，零除零时为零。

先对实光滑窗，第一行正是整数速度的磁系数能量式，因为积分向量等于 $f(R_j)z_{R,j}$。两份实窗相隔正距时，在 $L_j$ 作用后复内积为零。确实，在较早的一窗上，较晚一窗的原函数为常数。把较早一窗所得向量记作 $u$，则
$$
          2(1-S^2/j^2)(1-\cos(tM))u/t^2
$$
对充分小 $t$ 在较晚窗的左端以内，且磁系数为零。故与较晚窗的向量配对为零。$j=0$ 时省去自旋因子，同理成立。让 $t\to0$ 得所称复正交。按两份测度 $dr$ 及 $\rho_j dr$ 同时作有界逼近，先取分离区间，再让间隙消失，用 $L_j$ 闭性即得复阶梯窗及一般有界 Borel 窗的第一式。以 $L_j^{-1}g$ 配对取对偶得第二式。

## 只用单磁试腿的界

固定一个实偶光滑概率窗，支在 $(-1,1)$ 内，其余弦变换记 $\chi$。取 $u_b=\chi(bM)\Phi$，则 $u_b\in U_{b,0}$ 且 $c_X(u_b)=1$。有
$$
   \boxed{\quad
      \int_0^b\frac{|1-\langle u_b,z_{r,j}\rangle|^2}{\rho_j(r)}\,dr
           \ \le\ \|(1-\chi(bM))\Phi/M\|^2
           \ \lesssim_\chi\ b^2 h(1/b)^2 .
       \quad}                                                        \tag{2}
$$
常数与 $X,j,b$ 无关。确实对 $0<a<b$ 用 $g=u_a-u_b$，在 $a\le r<b$ 上 $\langle u_a,z_{r,j}\rangle=1$，在 $r\ge b$ 上差为零。对 $g$ 的逆质量范数令 $a\downarrow0$，在 $bM\le1$ 用 $|\chi(aM)-\chi(bM)|\le C (bM)^2$，在 $bM>1$ 用常数。按滑动幂和二幂带求和，高端只需 $h(Lt)\lesssim L^{\delta_+} h(t)$ 对 $L\ge1$ 且 $\delta_+<1$，低端用总量界。由此得 (2)。

特别对每个 $j$ 和每个 $B>0$ 有
$$
  \boxed{\quad \int_0^B\frac{dr}{\rho_j(r)}<\infty,\qquad
        \int_0^B\frac{dr}{\rho_j(r)}
          \lesssim b^2h(1/b)^2
      \quad\text{若 } b\ge B,\quad
                  \|u_b\|\sqrt{F_j(B)}\le\tfrac12 .
   \quad}                                                           \tag{3}
$$
对固定 $j,B$，这样的 $b$ 必存在，因为 $F_j(B)$ 有限且 $\|u_b\|\to0$。在该范围内 (2) 左边的分子至少 $1/4$。此证明也给到零半径的积分上盖。

## 相邻速度的共同部分

取 $j\ge1$ 并把第 $j-1$ 层也按分母 $j^2$ 扣除角速度，写
$$
     \widetilde\rho_{j-1}(r)=
       \frac d{dr}\|P_{r,j-1}\sqrt{T_{j-1}-X_{j-1}^2/j^2}\,z_{R,j-1}\|^2 .
$$
以[长度纤维 (6)](fiber.md)的 $\sigma_j$ 记相邻差密度。由 $W_j$ 的交织和两份交叉向量的三角不等式，
$$
       |\sqrt{\rho_j}-\sqrt{\widetilde\rho_{j-1}}|
          \ \le\ \sqrt{\sigma_j}\
          \le\ \sqrt{\rho_j}+\sqrt{\widetilde\rho_{j-1}}
                           \quad\text{几乎处处}.                    \tag{4}
$$
确实在每个区间作谱投影，取模长比较，最后用微分定理。最高角可不计入 (3)，但不能在 (4) 中直接将 $\widetilde\rho_{j-1}$ 写成 $\rho_{j-1}$。

**边界。** (3) 的选取条件仍含 $F_j(B)$。没有把逐阶的倒数可积改成同一 $b/B$ 对全部 $j$ 一致。

## 逆权的质量谱列

接 t16w [逆权 (1)–(3)](../20261211-conformal-locality/disk/inverse.md)、[伸缩乘子 (1)](../20261211-conformal-locality/disk/schur.md)及[零行输出 (1)](../20261211-conformal-locality/horizon/current.md)。在其直积分上取 $y=\log R_j,\ x=-\log M$，伸缩均为平移，Fourier 核为 $e^{-ipy}$。从 $y$ 表示到 $x$ 表示的酉变换记为乘子 $H_j(p)$，静止自旋在后者为常角算子。前者的 $T_j,X_j,N_j$ 也为常角算子，因为它们既与长度又与伸缩对易。用磁系数径向方向 $e_j=a_j/\|a_j\|$，令
$$
       h_j(p)=H_j(p)e_j,\qquad
       F_\delta(p)=2^{ip}\frac{\Gamma((\delta+ip)/2)}
                                     {\Gamma((\delta-ip)/2)} .
$$
对任意 $b(l)=\sqrt{A+B l^2}$，要求根号内在 $|l|\le j$ 非负，有
$$
   \boxed{\quad
      \|b(S)^s h_j(p-is)\|
       \le |F_\delta(p-is)|\,\|\sqrt{T_j} b(N_j)e_j\|^s
                        \quad(p\in\mathbb R,\ 0<s<1).
   \quad}                                                           \tag{5}
$$
这里 $h_j$ 从实边向下作解析延拓。证明只用磁系数向量的同次性。

确实，取 $u(y)=e^{\delta y}f(e^y)$，先取 $u$ 光滑紧支。记 $W u$ 为 $u e_j$ 在 $x$ 表示的像。由整数速度 (3) 及本页复窗论证，
$$
    \|b(S)e^{-x}Wu\|^2
       =\|\sqrt{T_j}b(N_j)e_j\|^2
                        \|e^{-y}(u'-\delta u)\|^2 .
$$
故 $W(\partial_y+2)^{-1}$ 在普通及权 $e^{-y}$ 到权 $e^{-x}$ 的二次范数间都有界。第二种情形可先对紧支输入取向右的指数卷积，再光滑截断去尾。其平移乘子 $h_j(z)/(2+iz)$ 在 $-1<\Im z<0$ 有界全纯。具体对紧支两槽取 $e^{-isx}W(\partial_y+2)^{-1}e^{isy}$ 的矩阵元，$-1\le\Im s\le0$ 用三线，实部平移对应 Fourier 频率平移，因而所得乘子满足分布 Cauchy–Riemann 方程。下边界几乎处处有
$$
   \|b(S) h_j(p-i)\|
            = |1-\delta+ip|\,\|\sqrt{T_j} b(N_j)e_j\| .
$$
再取 $f$ 在零附近为一且紧支，$Wu$ 仍有 $e^{-x}$ 图，而 $\widehat u$ 在 $-i\delta$ 有单极点。$\widehat{Wu}=h_j\widehat u$ 在 $-\delta<\Im z<0$ 由加权 Fourier 变换及边值唯一性成立，故 $h_j(-i\delta)=0$。$F_\delta$ 在条带内只有这一个单零点，两边模分别为一及 $|1-\delta+ip|$。对 $b(S)^{iz}h_j(z)/F_\delta(z)$ 用三线即得 (5)，增长由 Gamma 比的多项式界控制，$b$ 有零时先给 $A$ 加正数再取极限。没有在条带上边之外取得统一反演，也未由 (5) 上盖 $B_j$。
