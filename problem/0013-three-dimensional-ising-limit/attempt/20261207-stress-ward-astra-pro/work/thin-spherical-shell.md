# 完整格球面薄壳内的绝对抵消

保持[两磁源、球心及原四次和六次分裂](spherical-source-shell.md)。$y$ 为上磁端，$z$ 为下磁端，$s=y-X$。在正 Coulomb 分支，设 $A_c=\lim_{|s|\to\infty}|s|_2G(s)>0$，取原非零接触记录 $R$。以下使用 $RA_R^{-2}g(y/R)f(z/R)$ 的原体项单位。可以选取 $L=o(R)$、$M\to\infty$、$M=o(L)$，使下列结论同时成立。将 $[L^2,4L^2)$ 内的整数按连续 $M$ 个一段划分。至少一个固定正比例的段 $I$ 给出完整格球壳
$$
 A_I=\{s\in\mathbb Z^3:|s|_2^2\in I\},\qquad
 W_I=\sum_{n\in I}\frac{r_3(n)}{\sqrt n}\asymp M,\quad
 r_3(n)=|\{s:|s|_2^2=n\}|.
$$
每个这样的壳有 $\Theta(LM)$ 枚锚位移，厚度为 $O(M/L)$ 格。它保留所有角方向、两种真实磁端放置和全部原耦合。记 $D_{4}(X;y,z),D_6(X;y,z)$ 为四次、六次各自加回全部分裂的完整有源读数，在此处尚未乘原窗权。一致于这些段，有
$$
 {R\over A_R^2}\sum_{y,z}g(y/R)f(z/R)\sum_{s\in A_I}
       \big(|D_4(y-s;y,z)|+|D_6(y-s;y,z)|\big)=o(1).                 \tag{1}
$$
对每个基本分裂的普通磁腿 $H$ 与差腿 $L_B$，$\lambda_H=\lim H/G$、$\ell_B=b(O_B)/b(d)$ 沿用[格上整层系数](odd-layer-amplitude.md)。记 $S_{\rm near},S_{\rm far}$ 分别将差腿接到 $y,z$，则
$$
 \binom{S_{\rm near}}{S_{\rm far}}
 =2 A_c\,\lambda_H\ell_B\,\mathcal C_R W_I
              \binom{-1/3}{1}+o(1).                                  \tag{2}
$$
(2) 的余差在绝对 Ward 单位趋零，连同 (1) 可对同一段中任意一批**完整**格球面一致使用，将 $W_I$ 换为该批实际的权和。对于整段，将 (2) 乘回[全部十个四次三槽及六次三类分裂的原系数](spherical-source-shell.md)，四次净分裂为 $-\Theta(M)$，六次的三类净分裂均为 $+\Theta(M)$。六点、八点全连通项分别补回各自的净分裂，绝对误差为 $o(1)$。

## 在每一个整数球面上求两腿

令 $r=\sqrt n\in[L,2L]$，$G(s)=A_c/r+o(1/r)$ 对整个球面一致。正 Coulomb 分支还在 $|s|=r$ 上有
$$
 H(s)=A_c\lambda_H/r+o(1/r),\qquad
 L_B(s)=-2 A_c\ell_B s_q/r^3+o(1/r^2).
$$
第二式只需绝对尺度的一致渐近。分离紧环上[格上偶极和其差分 (5)–(6)](odd-layer-amplitude.md)给出等度连续性及 Coulomb 偶极极限；普通腿只用单源比值。恒等式 $\sum_{|s|^2=n}s_q^2=n r_3(n)/3$ 来自立方置换。故近普通腿的零次球面矩为 $(A_c\lambda_H+o(1))r_3(n)/r$，差腿的一次纵向矩为 $(-2 A_c\ell_B/3+o(1))r_3(n)/r$。无须假设各个整数球面的点在角向均匀分布。

换元 $X=y-s$。把上窗平移权 $g((X+s)/R)$ 在远差腿放置展至零阶；近差腿放置则先配对 $s_q\leftrightarrow-s_q$，再将上窗差写为 $s_q\partial_qg(X/R)/R$ 加 $O(|s_q|L/R^2)$ 倍固定包络。其余坐标在此反射下保持不变。远磁窗与原切口各有固定宏观缓冲，$RJ_{0,R}(L_B)=2\ell_B\mathcal C_R+o(1)$、$J_{q,R}(H)=\lambda_H\mathcal C_R+o(1)$，[读数与包络界见 (1)–(2)](spherical-source-shell.md)。球面上 $\sum |H|+\sum |s_qL_B|\le C r_3(n)/r$。由此单面 (2) 的误差至多 $\eta_{L,R}r_3(n)/r$，其中 $\eta_{L,R}\to0$ 当 $L\to\infty,L/R\to0$；对全部原槽统一。这个上界可在对每个平方半径取绝对值后相加。

## 对整个厚带先估完整体项

记 $E_n$ 为 (1) 左端只取 $|s|_2^2=n$ 的非负数。取 $L\le\tau R/4$。在 $L\le |s|_2\le2L$ 中，若 $|s_\perp|_\infty\ge L/4$，对每条纵线先允许其全部纵坐标。[原四、六次的逐端点、逐锚整线界 (6)](moving-source-line.md)给每线 $CR G(s_\perp)\epsilon(cL)\le C R\epsilon(cL)/L$。至多 $C L^2$ 条纵线。若 $|s_\perp|_\infty<L/4$，必有 $|s_q|>L/2$。完整体项在该非磁端区域为轴键差 $m_X$ 与四奇键取向 $J_X$ 的固定线性组合；[两条反向半射线的原窗界 (6)](source-dipole-coefficient.md)在 $b=\lceil L/4\rceil,\ k=\lfloor L/2\rfloor-1$ 时至多给 $C L^2 R G(kq)\epsilon(cL)$。两部分相加得
$$
                  \sum_{L^2\le n<4L^2}E_n\le C R L\epsilon(cL).       \tag{3}
$$
这里 $\epsilon$ 为原仓相邻近根的避让率。绝对值在真实两源的有源矩外、在坐标和与磁窗和内。选 $h_R\to\infty$ 充分慢，令 $L=\lfloor R/h_R\rfloor$，从而 $u_R=(R/L)\epsilon(cL)\to0$，即 (3) 除以平方半径数是 $o(1)$。

## 薄壳的格磁质量与同时选取

直接计数有
$$
 \sum_{L^2\le n<4L^2}\frac{r_3(n)}{\sqrt n}\asymp L^2,\qquad
 \sum_{L^2\le n<4L^2}\frac{r_3(n)^2}{n}\le C L^2 .                  \tag{4}
$$
第一式用格球体积。为证第二式，设 $|x|=|y|\le2L$，令 $p=x-y,\ t=x+y$，则 $p\cdot t=0$ 且 $|p|,|t|\le4L$。$p=0$ 给 $O(L^3)$。其余写成 $p=dv$，$v$ 本原。$v^\perp\cap\mathbb Z^3$ 在半径 $4L$ 内的点数至多 $C(1+L+L^2/|v|)$：选 $v$ 最大绝对分量为第三分量，模 $|v_3|$ 解 $v_1 t_1+v_2t_2=0$。写 $h=\gcd(v_2,|v_3|)$，则 $t_1$ 是 $h$ 的倍数，每个这样的 $t_1$ 只允许 $t_2$ 的一个模 $|v_3|/h$ 余类，且 $t_3$ 唯一。这给所写上界。再用
$\sum_{0<|v|\le4L}\lfloor4L/|v|\rfloor/|v|=O(L^2)$，
得所有等径有序对至多 $C L^4$。除以 $n\ge L^2$ 即证 (4)。

现选整数 $M\to\infty$ 足够慢，使 $M=o(L)$、$M(u_R+\eta_{L,R})\to0$。丢去最后不足 $M$ 个平方半径的余段，(4) 的 Schwarz 界给所失权 $O(L\sqrt M)=o(L^2)$。设等长段数为 $N\asymp L^2/M$；则 $N^{-1}\sum_I W_I\asymp M$，$N^{-1}\sum_I W_I^2\le C M^2$。二阶矩不等式给固定正比例的段有 $cM\le W_I\le CM$（大端再用 Markov）。由 (3)，每段 $\sum_{n\in I}E_n$ 的平均仅为 $O(Mu_R)=o(1)$。用阈值 $\sqrt{Mu_R}+1/L$，仅须再去掉 $o(N)$ 段即可得到 (1)。余下这些段满足 $\eta_{L,R}W_I=o(1)$，由单面估计得 (2)。这个取段步骤保留每段内的全部平方半径。对全体段求和时，(3) 只给 $O(RL\epsilon(cL))$，跨全部球壳及球外区域的阶一补偿仍待控制。

## 两个分支上原磁窗的裸差腿

还有一项结论适用于包括 $\delta_R=\chi_R/R^2\to0$ 在内的全部带电记录，不需为各分支另选磁窗。存在固定 $0<\rho_-<\rho_+$（沿子列固定内径即可）、整数 $M_R$ 以及 $b_R\uparrow\infty$，其中 $M_R\asymp b_R/\delta_R=o(R)$，使 $[(\rho_-R)^2,(\rho_+R)^2]$ 内正比例的连续 $M_R$ 段仍满足 (1)。每个这样的**完整**薄壳上，六次的裸差腿与五槽普通腿的两放置合计为 $+\Theta(b_R)$，四次的裸差腿与全部十组三槽普通腿的两放置合计为 $-\Theta(b_R)$。六点及八点全连通仍按绝对 $o(1)$ 补回各自全部真实分裂；弱分支含其它差腿的净分裂系数尚待确定。

为证，先在裸差腿中把普通腿取作 $G$。记 $V=z-y$、$v=V+s$，则格上严格有
$$
 G(s)D(v)+D(s)G(v)=F(s,v)-F(s-q,v-q),\qquad
 F(s,v)=G(s+q)G(v)+G(s)G(v+q).                                      \tag{5}
$$
以 $T(j)$ 表示原窗在整个球 $|s|_2\le j$ 内的此核读数。对横坐标 $p$ 的纵列端取 $N=\lfloor\sqrt{j^2-|p|_2^2}\rfloor$。用 $G(p+Nq)=G(p-Nq)$，(5) 在每列只留下两项：$G(p+(N+1)q)$ 乘位于 $V+p\pm Nq$ 的二点差，及 $G(p+Nq)$ 乘位于 $V+p\pm(N+1)q$ 的差，均取正端减负端。对于一段跨度 $2h$ 的中心差，可望远镜成 $h$ 个两格中心差，各带一枚真实的有界平移磁窗。在 $j\le\rho R$ 时，其中每个两格差在磁窗上为 $2\mathcal C_R+O(\rho+R^{-1})$：把 $p$ 与纵向位移平移到光滑上窗，远差腿符号固定，配固定正包络的绝对读数一致有界。故逐球有
$$
  T(j)=[\mathcal C_R+O(\rho+R^{-1})]P(j),\quad
  P(j)=2\sum_{|p|\le j}\big[N G(p+(N+1)q)+(N+1)G(p+Nq)\big].        \tag{6}
$$
这一步直接计算**有限远端**的球边界。误差只乘边界权，即使内球磁质量远大于它仍适用。

先固定小 $\rho=\rho_+>0$，令 $J=\lfloor\rho R\rfloor$。原记录有 $G((R-2)q)\ge c\chi_R/R^3$，故保留 $|p|\le J/2$ 就给 $P(J)\ge c_\rho\chi_R$。另一方面，$P(j)\le C$ 倍 $j/16\le|s|_\infty\le j/11$ 区间内磁质量：边界腿由 MMS 至多为 $G(\lfloor (j-2)/\sqrt3\rfloor q)$，该环内的每条腿却至少有此量，且有 $\gtrsim j^3$ 条。取有限个内半径 $j_i=\lfloor 2^{-i}\rho R\rfloor$，这些环两两分离。选取的半径数充分大且与 $R$ 无关，就有其中一个 $k$ 使 $P(k)\le d P(J)$，$d>0$ 可预先定得充分小。由于 (6) 中首系数有统一正上下界，得到
$$
                     T(J)-T(k)\ge c'_\rho\chi_R.                      \tag{7}
$$
可按有限个 $k$ 的比例选子列固定 $\rho_-$，也可在每个带电尺度用上述有限表。在此环上 $|s|\asymp R$ 且远端亦与锚有宏观缓冲，因此普通腿替换 $H=\lambda_HG+o(a_R)$ 对近、远放置均一致，$a_R=\chi_R/R^3$。两处裸差腿各有 $C_{\rho_-}a_R/R$ 的点态上界。所有球面合计的替换误差为 $o(\chi_R)$。

为在一个真正的薄壳内保留严格幅度，令 $t_n$ 为 (5) 原窗在单面上的读数。在这里 $|t_n|\le C\delta_R r_3(n)/R$（取两放置的绝对值相加也适用）。同一球面改用 $H$ 产生的绝对误差至多 $e_R\delta_R r_3(n)/R$，其中 $e_R=o(1)$。由 (3) 的纵线证明，或直接用[轴向线和界 (6)](moving-source-line.md)及[管外段界 (6)](source-dipole-coefficient.md)，此固定环上的 $\sum E_n\le C\chi_R\epsilon(c_{\rho_-}R)$；只须在各线起点用 $G(\lfloor c_{\rho_-} R\rfloor q)\le C_{\rho_-}a_R$。取 $b_R$ 足够慢使 $b_R(e_R+\epsilon(c_{\rho_-}R))\to0$，并令 $M_R=\lceil b_R/\delta_R\rceil$。由 $\chi_R\gtrsim R^{4/3}$ 可同时使 $M_R=o(R)$。由 (4) 在定比尺环上的同一计数，$\sum(r_3(n)/R)^2=O(R^2)$，最后不满整段的余段只损失 $o(\chi_R)$。对等长段以均匀概率记平均，(7) 与二阶矩于是给
$$
  \mathbb E\sum_{n\in I}t_n\ge c b_R,\qquad
  \mathbb E\Big(\delta_R\sum_{n\in I}r_3(n)/R\Big)^2\le C b_R^2 .
$$
第二式也上盖 $\mathbb E(\sum_{n\in I}|t_n|)^2$ 的常数倍意义下的大小。故正比例的段既有 $\sum_{n\in I}t_n\ge c' b_R$，又有 $\delta_R\sum_{n\in I}r_3(n)/R\le C'b_R$：将第一式中小于 $c b_R/2$ 的部分移去，然后用 Schwarz 及第二式，最后再去掉大质量尾。与上节相同，$\sum_{n\in I}E_n$ 的平均为 $O(b_R\epsilon)=o(1)$，只须再丢掉零比例的段便得 (1)。在这些段上 $H$ 的替换误差已降到**绝对** $O(b_Re_R)=o(1)$。于是每个裸差腿分裂都等于 $\lambda_H\sum_{n\in I}t_n+o(1)$；按[普通磁系数的严格符号](mesoscopic-bulk-coefficient.md)乘回 $b_I\lambda_I>0$ 或 $\sum_P b_P\lambda_P<0$ 完成证明。这些同时包含两个磁端放置的估计没有假设弱分支的球面对称标度极限。
