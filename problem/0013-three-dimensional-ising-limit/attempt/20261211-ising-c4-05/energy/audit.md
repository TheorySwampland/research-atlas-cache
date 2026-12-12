# 真空乘法与推进剖面的独立复核

**ising-05 第二批，Lacia，2026-12-12 UTC。** 复核对象为本端[真空乘法稿 (2)–(8)](../boost/potential.md)及[推进极限稿 (1)–(7)](../boost/limit.md)。在两稿采用的前提下未发现实质缺口。另给推进稿 (7) 的定量界及其对真面标记的推论。此处未独立核验全套光面模代数或上游臂估计，结论均为条件证明。采用真面 $L^2(\pi)$ 内积对右槽线性的约定。$A$ 为物理时间非负生成元，$P_s=e^{-sA}$，$\mathcal E(u)=\|\sqrt A\,u\|^2$，$\mathcal V=\operatorname{Dom}\sqrt A$。

## Kato 型上盖

写 $W(v)=r^2 E[\int g(z)T^E_{ab}(z,v)\,d^2z\mid\xi_0]$。对高度导数 $W^{(j)}$ 在 $r/2\le v\le2r$ 使用半径 $r/16$ 的壳。所需导数是点插入相对外读数后的导数，可以取[点插入 (1)–(2)](../../20261211-conformal-locality/local/point.md)给出的壳代表，无须固定样本的壳变量逐点可微。

1. 对 $s\le r/4$，把上述壳及其导数代表移到高度 $s+v$ 后作积分，记所得随机变量为 $Z$，含因子 $r^2$。由分隔，
   $$
         E[Z\mid \xi_0,\xi_s]=W^{(j)}(v)(\xi_s),\qquad
         E[Z\mid \xi_0]=W^{(j)}(v+s)(\xi_0).
   $$
   故乘法稿 (2) 的差至多是 $\operatorname{Var}(Z\mid\xi_0)$。关键是方差中两枚壳须在同一个上半空间中取样。给定 $\xi_0$ 后，二者相距 $d\gg r$ 时在第一枚壳外围置一半径 $d/4$ 的半盒，给定侧顶壁后内外独立。第一枚壳的条件均值对该壁的振幅至多 $C r^{-3-j}(r/d)^p$，第二枚壳与此壁的相对密度误差至多 $C(r/d)^p$。两笔共同实场估计正是 [03 两臂稿 (3)](../../20261211-ising-c4-03-even-channel/plane/diagonal.md)所用的贴壁盒几何，$p>1$，允许固定倍率的高度余量。第二笔可在第二枚壳周围再取一枚半盒。故条件协方差受 $C r^{-6-2j}(1+d/r)^{-2p}$ 控制，邻近时直接用有界性。用 $r^4$ 和两份 $g$ 积分，核的一次范数 $O(r^2)$，共为 $C r^{-2j}\|g\|_2^2$。壳可先用有缓冲的等上界连续柱函数，按[真面强传递](../../20261211-tangent-uniqueness/fk/sharp.md)传给条件二阶矩，再在固定几何上逼近。无需令概率一的集合同时适用于每一对位置，和任意非负有界底面读数配对即可积分。
2. $W(v)$ 的正时间关系意味着它在任一正的紧时间段上是各有限阶生成元图中的光滑曲线。对每个固定 $v$，自身及各导数均可用紧支有界正高度预测实现。设 $\gamma(w)=\int|D_z w|^2 M(dz)$。用[链式 (2)](chain.md)对 $w_s=W^{(j)}(v-s)$ 微分，$w_s'=Aw_s$，故
   $$
     \frac{d}{ds}P_s |w_s|^2=2P_s\gamma(w_s).
   $$
   可在一次空间中积分，因为 $D$ 在 $\mathcal V$ 至 $L^2(\pi M)$ 连续，因而 $\gamma$ 在一次空间连续，且 $A|w_s|^2$ 的链式右端在一次空间连续。取 $h=r/4$，$v\in I=[3r/4,3r/2]$，$v-h\ge r/2$，即得乘法稿 (3)。对每张记录的 $L^2(M)$ 使用
   $$
          \|k(v_0)\|^2\le C\int_I (r^{-1}\|k(v)\|^2+r\|k'(v)\|^2)\,dv
   $$
   于 $k(v)=D W(v-s)$，$v_0=r+s\in I$。一维绝对连续代表可直接由 $D W(r)+\int_r^{v-s}D W'(q)dq$ 定义，故在指定点无版本问题。左端为 $\gamma(W(r))$，右端作用 $P_s$ 并对 $0\le s\le h$ 积分，用前一步分别取 $j=0,1$，得乘法稿 (4)。不能直接从某一张记录上的时间平均推出瞬时一致界。
3. 对 $V\ge0$ 满足 $\|\int_0^h P_s V ds\|_\infty\le L$，用整段求和给 $R=(A+h^{-1})^{-1}$ 的 $RV\le L/(1-e^{-1})$。记 $R$ 的对称转移测度为 $Q(dx\,dy)=\pi(dx)R(x,dy)$。则
   $$
    \iint |\phi(x)|\sqrt{V(y)}\,\sqrt{V(x)}|\psi(y)|\,Q(dx\,dy)
      \le \Big(\int|\phi|^2 RV\,d\pi\Big)^{1/2}
          \Big(\int|\psi|^2 RV\,d\pi\Big)^{1/2}.
   $$
   因此先截断 $V$，有 $\|\sqrt V R^{1/2}\|^2\le L/(1-e^{-1})$，再单调取限得乘法稿 (5)。不需要转移相对 $\pi$ 有密度。
4. 对预测核上的复 $u$，先在[链式 (1)](chain.md)中取 $\psi=|u|^2$，再 Cauchy，得
   $$
      \left|\int |u|^2 A W(r)\,d\pi\right|
        \le 2\mathcal E(u)^{1/2}
             \left(\int |u|^2\gamma(W(r))\,d\pi\right)^{1/2}.
   $$
   固定 $r$ 时 $AW(r)$ 为有界函数，故右侧用 (5) 后以型核逼近即得乘法稿 (6)。这里没有要求一般型域元的平方也在型域内。令 $Z_v=r^{-2}W(v)$，对每个 $v$ 按尺度 $v$ 重新用 (6)。由 $A Z_v=-\partial_v Z_v$，在无穷远的端值为零，且
   $$
        r^2\int_r^\infty v^{-2}\,dv=r,\qquad
        r^2\int_r^\infty v^{-5/2}\,dv=2\sqrt r/3,
   $$
   即得 (7)。
5. 两次分离守恒和两次水平分部给正号 $\partial_v^2 U_{33}(f,v)=\sum_{a,b=1}^2 U_{ab}(\partial_a\partial_b f,v)$。因此乘法稿 (8) 是以无穷远两次零边值确定的原函数。在型算子范数中，$v Z_v$ 在 $(0,\delta)$ 受 $C(1+v^{-1/2})\|g\|_2$ 控制，在 $(\delta,\infty)$ 用 $C v^{-2}\|g\|_1$，两者均可积。这也直接说明 $(v-t)_+$ 换 $v$ 可以在范数中取限。没有得到 $U(f,t)\Omega$ 在真面二次空间的强极限。

## 推进的符号及型域

[法向稿 (1)–(3)](normal.md)给 $L_f=-\mathcal R_3(f)$。两枚正高度面预测配对时，欧氏零时插入为 $-L_f+\mathcal U_f$，从正高度移到零时用[通量 (1)](../../20261211-conformal-locality/choice/comparison/flux.md)。[08 实时间稿 (3)](../../20261211-ising-c4-08-even-spectrum/operator.md)的两时间指标贡献 $(-i)^2=-1$。故 $T^M_{00}=L_f-\mathcal U_f$。先对同一正间隔的面柱传递读数做即可。这是所有有限能量幂的图核，先固定小正间隔作二次逼近，再撤间隔。由该稿 (4) 控制原点型，再用法向稿和乘法稿的型界延伸。有限能量幂图的稠密性不能只由 $\mathcal V$ 稠密性代替。

沿用推进稿的 $a,b,k,u,v$ 和 $B_\epsilon$。$B_\epsilon A B_\epsilon^*=(\epsilon a+\epsilon^{-1}b)/\sqrt2$。零时 $x=\sqrt2\epsilon v$，推进后 $u=-\epsilon^2v$。新时间向量 $(\epsilon,\epsilon^{-1},0)/\sqrt2$ 出现两次，乘 Jacobian 和外面的 $\sqrt2\epsilon$ 后，得到
$$
       T^M(n,n)=T^M_{vv}+2\epsilon^2 T^M_{uv}+\epsilon^4 T^M_{uu},
                \qquad n=(\epsilon^2,1,0).
$$
先取 $\chi,g$ 都实，复窗最后按线性扩充。记 $\mathscr T$ 为图上该型的积分，$\mathscr T_\rho$ 表另乘光滑阶跃。若 $C,J$ 为紧含在左、右楔的 Hermitian 光滑局域算子，$Z=CJ\Omega$，$\rho$ 在正半轴远端取一，负半轴远端取零，只有在两支撑留下的间隙中变化，则
$$
 \begin{split}
   \langle C\Omega,\mathscr T J\Omega\rangle
      &=\langle\mathscr T_\rho\Omega,Z\rangle+
                        \langle Z,(\mathscr T-\mathscr T_\rho)\Omega\rangle\\
      &=\mathcal I(\mathscr T_\rho\Omega,Z)+\langle Z,\mathscr T\Omega\rangle .
 \end{split}
$$
第一项将 $C$ 移到右侧，第二项将 $J$ 移到左侧。用[增广网 (1)](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)可对紧支图各片先作时间涂抹再撤回，光滑群卷积后的有界算子保持各能量幂图。$\mathcal I(p,q)=\langle p,q\rangle-\langle q,p\rangle$，恰是 [08 光面通量 (1)](../../20261211-ising-c4-08-even-spectrum/ward/flux.md)所需的差。没有 $i$ 或二的额外因子。

该通量式在[有限轨道窗](../../20261211-ising-c4-02-entropy/balance/ward.md)上可用任意有界非负中心权。若欲避开同时选取每条纤维的全套楔测试，可先只用两组小菱形内的有界磁生成元、有限积与光滑群卷积的可数表，及 $\chi,g$ 的可数光滑稠密表。在每条纤维都可用磁网循环性和小时间卷积得到 $\mathcal V$ 稠密性。对这些配对，光面波在图对偶中的收敛由下一节逐条给出，有界中心权得到通量式的各个满测集。于是某一公共满测纤维满足推进稿 (1)，以单位换元搬回指定切线，所有紧支窗按有界型和全质量上盖一起延拓。$G_1=1$ 只须在 $b>0$ 的部分，故对角正测度的全质量为 $\langle b+\epsilon^2 a\rangle$，极限为 $\langle b\rangle$，没有质量从无穷远补入。

## 定量的图对偶估计

设 $\chi,g$ 固定紧支光滑实窗，令 $\chi_R(x)=\chi(x/R)$，$g_R(y)=g(y/R)$，$R\ge1$。写 $\mathscr T_{\epsilon,R}$ 与 $\mathscr T_{\epsilon,R,\rho}$ 为上述两份图积分，令
$$
      \mathfrak t_{R,\rho}
           =\iint g_R(y)\rho(v)T^M_{vv}(0,v,y)\Omega\,dv\,dy .
$$
阶跃非降、导数支在 $[-1,1]$。取足够大的固定 $N$，$\|q\|_{-N}=\|(1+A)^{-N}q\|$。有
$$
 \boxed{\quad
   \|\mathscr T_{\epsilon,R}\Omega\|_{-N}
     +\|\mathscr T_{\epsilon,R,\rho}\Omega-\chi(0)\mathfrak t_{R,\rho}\|_{-N}
               \le C_{\chi,g}(\epsilon+\epsilon^2 R).
 \quad}                                                           \tag{1}
$$
常数对上述单调阶跃一致。特别 $R=1$ 给推进稿 (7) 的 $O(\epsilon)$ 形式。

证明。设 $w=b-\epsilon^2 a$，$\lambda=\sqrt2\epsilon/R$。取真空偏振的每一分量，用 [08 光面通量 (4)](../../20261211-ising-c4-08-even-spectrum/ward/flux.md#三维薄层)的权，记 $P_\epsilon$ 为 $T^M(n,n)$ 的系数，$P_0$ 为 $T^M_{vv}$ 的系数。则
$$
  |P_0|\le C b^2,\qquad |P_\epsilon-P_0|\le C(\epsilon^2 ab+\epsilon^4a^2),
     \qquad |P_\epsilon|\le C(w^2+2\epsilon^2 k^2).
$$
末式直接用两点偏振的对角元。若 $m^2=2ab-k^2$，则
$L(n,n)=(b+\epsilon^2a)^2-2\epsilon^2m^2=w^2+2\epsilon^2 k^2$。这给小 $w$ 额外的抵消，下面用以处理大横窗。底测度在每条切线上只需 $\rho_j([0,M])\le C M$，其与质量壳测度 $d^2p/(2\sqrt{|p|^2+m^2})$ 的积在 $\{a+b\le L\}$ 上质量为 $O(L^2)$，且 $b=0$ 无质量。

取 Fourier 号为 $e^{iwv}$。整窗与阶跃窗 Fourier 量均有 $C/(\lambda+|w|)$ 上盖。若 $b\ge2\epsilon^2a$，则 $w\ge b/2$。整窗有额外的迅降，乘 $P_\epsilon$ 后至多 $C\lambda$。阶跃窗用
$$
   -iw\widehat{\chi(\lambda\,\cdot)\rho}(w)
      =\chi(0)\widehat{\rho'}(w)+O(\lambda)+O(\lambda/|w|).
$$
第一误差来自 $|v|\le1$ 的 $\rho'$，第二误差来自 $\lambda\chi'(\lambda v)\rho(v)$ 再分部一次，其导数一次范数至多 $C\lambda$。把 $P_\epsilon/w$ 换成 $P_0/b$ 的代价至多 $C\epsilon^2 a$，把 $\widehat{\rho'}(w)$ 换成 $\widehat{\rho'}(b)$ 的代价至多 $C b\epsilon^2a$，这里已含 $P_0/b$。故差至多
$$
                C(1+a+b)^2(\lambda+\epsilon^2).
$$
若 $0<b<2\epsilon^2 a$，直接用 $|P_\epsilon|\le C\epsilon^4a^2$ 与 $1/\lambda$ 只给 $O(\epsilon^3 R a^2)$。为得到 (1)，使用上面的末式和横窗频率。对两种窗均有
$$
 \begin{split}
   |\widehat g_R(k)|\,\frac{|P_\epsilon|}{\lambda+|w|}
       &\le C R (1+R|k|)^{-2}
               (|w|+\epsilon^2k^2/\lambda)\\
       &\le C(\epsilon^2 R a+\epsilon).
 \end{split}
$$
光面阶跃极限项另付 $C R b\le C\epsilon^2 R a$。在第一种情形用 $|\widehat g_R|\le C R$，合并后以足够负能量幂积分得 (1)。全程可容许 $\rho'$ 逼近零点的正单位质量。

## 同槽正测度的定量版本

以 $\nu_{\epsilon,\psi}$ 表推进稿 (2) 左边的正测度，$\nu_{0,\psi}=\delta_0\otimes\langle\psi,bG_{dy}\psi\rangle$。存在 $\mathcal V$ 中稠密的复线性子空间 $\mathcal D$，其每一向量有
$$
  \boxed{\quad
     |(\nu_{\epsilon,\psi}-\nu_{0,\psi})(\chi_R\otimes g_R)|
         \le C_{\psi,\chi,g}
               \left(\sqrt{\epsilon/R}+\epsilon+\epsilon^2R\right).
  \quad}                                                          \tag{2}
$$
未声称常数只依赖能量型范数。固定 $\chi,g$ 后，(1) 在一对楔向量上的费用为 $C\|(1+A)^N Z\|(\epsilon+\epsilon^2 R)$，其中 $Z=CJ\Omega$。势的型界用 $c_1(\chi_R\otimes g_R)=O(1)$，$c_2(\chi_R\otimes g_R)=O(R^{-1})$，$\mathcal E(\psi_\epsilon)\le C_\psi/\epsilon$，取 $\delta=\sqrt{\epsilon R}$。乘 $\sqrt2\epsilon$ 后费用为
$$
    C_\psi(\epsilon/\delta+\delta/R+\sqrt{\epsilon\delta}/R)
                                \le C_\psi\sqrt{\epsilon/R}.
$$

说明怎样把这两条异槽上盖用于同槽。取 $\Delta$ 为右楔模算子，$J_W$ 为模共轭，$e^{itB}=\Delta^{-it/(2\pi)}$。选右楔紧局域、光滑群卷积后的有界算子 $J$，先取 Hermitian。记 $J_t=\operatorname{Ad}(e^{itB})J$，$C_s=\operatorname{Ad}(e^{isB})(J_W J^* J_W)$，后者在左楔局域。取
$$
    \psi=\int e^{-t^2}J_t\Omega\,dt
        =\int e^{-(s+i\pi)^2} C_s\Omega\,ds .
$$
这里 $J_W J^* \Omega=\Delta^{1/2} J\Omega=e^{-\pi B}J\Omega$。第二个 Gaussian 窗的 Fourier 量是 $\sqrt\pi e^{-B^2/4}e^{\pi B}$，故两式相同。两积分在一切固定能量幂图中绝对收敛。若 $C_s,J_t$ 各自来自不同算子，仍可在一对这样的向量间作双积分。每对参数的楔间隙虽不一致，(1) 的常数不依赖阶跃的宽度。$\|(1+A)^N C_s J_t\Omega\|$ 至多为 $C e^{N'(|s|+|t|)}$，对共同平移求导并用固定卷积核的各阶导数一次范数即可。因而可作 Gaussian 双积分得到 (2)。通量式若先只在有限窗成立，用相同的单位换元步骤。亦可先在各单切线以推进稿 (1) 确定固定 $R$ 时极限的值，(1) 的定量余项本身逐纤维成立。

$\mathcal D$ 取上述向量及将 $e^{-t^2}$ 换为各 $e^{-j t^2}$，$j$ 为正整数，所得向量的复张成。每个 $j$ 都在左槽相应地取 $e^{-j(s+i\pi)^2}$。归一后令 $j\to\infty$，在 $\mathcal V$ 中逼近所有右楔光滑局域向量。用磁网循环性及支撑足够小的时间卷积，这些向量在 $\mathcal V$ 中复张成稠密。

**边界。** (2) 允许 $1\le R\le\epsilon^{-1}$ 的一致近似。它本身没有给 $\int y^2\,d\nu_{\epsilon,\psi}$ 的一致可积性，也未把内部二阶矩 $\kappa$ 等同于截锥算子 $h$。
