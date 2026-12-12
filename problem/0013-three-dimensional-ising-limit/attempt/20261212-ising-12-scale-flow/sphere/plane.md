# 将分隔平面平移到偏心点的参考距离

Lacia，ising-12。三维最近邻单位键、精确临界、零场、无限体积自由态。第一节用 t16w [严格自由壁指数 (1)](../../20261211-conformal-locality/surface/arm.md)、t13s [任意共同实场交叉比 (3)](../../20261211-tangent-uniqueness/box/posterior.md#任意实背景下的两组极端交叉比)和[全尺度臂及滑动幂](../../20261211-tangent-uniqueness/box/sector.md)的候选输入。两端贴壁的论证也见 05 [贴壁振幅 (3)](../../20261211-ising-c4-05/wall.md#壁的薄条)。第二节为有限图恒等式。末节再用 02 [原格中心 (5)–(6)](../../20261211-ising-c4-02-entropy/front/center.md)、[偏心一阶 (2)](../../20261211-ising-c4-02-entropy/isolate/derivative.md)、[单侧换算 (4)](../../20261211-ising-c4-02-entropy/isolate/cap.md)及其上游。

## 原格的预测方差

格坐标为 $(t,x,y)$。在 $t=0$ 层取以 $x=R$ 为心、半径 $R$ 的开圆盘 $A$，标记 $p=(0,n,0)$，$R,n$ 正整数。记 $G(k)=E[\sigma_0\sigma_{(0,k,0)}]$，$g_n=\sqrt{G(n)}$。令
$$
    \tau=\frac n{2R},\qquad m=\lfloor\tau n\rfloor,\qquad
    \Sigma=\{x=m\},\qquad W_0=\{t=0,\ x>m\},\qquad
    U=A\triangle W_0 .
$$
$\Sigma$ 是三维中的整张竖直格面，$U$ 仅在零层。记 $\mathcal B$ 为 $\Sigma\cup U$ 的全部自旋，$f=E[\sigma_p\mid\mathcal B]$。若自由壁接线臂指数为 $p_*>1$，则对 $0<\tau\le\tau_0$、$\tau n\ge2$，
$$
  \boxed{\qquad
          0\le E f^2-G(2(n-m))
                      \le C G(n)\tau^{2p_*-1}.
          \qquad}                                                  \tag{1}
$$
常数不依赖 $n,R$。特别 $2p_*-1>1$。平移量 $m$ 取自偏心距 $1-n/R$ 的参考距离 $R[1-(1-n/R)^2]=2n(1-\tau)$，未用应力生成元选择平面。

只给定 $\Sigma$ 时，条件均值 $f_0$ 的平方均值为 $G(2(n-m))$，由空间反射和给定整面后的两侧独立。再给出 $U$ 中 $x<m$ 的部分不改变预测。余下只需在 $H=\{x>m\}$ 读
$$
         C_+=W_0\setminus A .
$$
取 $o=(0,m,0)$。以 $o$ 为心，$r=|(t,x,y)-o|_\infty$。$C_+$ 距 $o$ 至少 $n/2$，因 $x>m$ 有 $x>n^2/(2R)$，当 $x\le n$ 时盘外条件 $y^2\ge x(2R-x)$ 给出 $|y|\ge n/2$。当 $x>n$ 则直接有 $x-m\ge n/2$。同理 $C_+$ 与 $p$ 也有至少 $c n$ 的距离，例如 $x\in[n/2,3n/2]$ 时仍由盘外条件。因而在 $p$ 周围半宽 $c' n$ 的完整小盒内，给定盒壁后预测 $\sigma_p$ 的磁化绝对值至多 $C g_n$，由正边界臂。这个小盒避开全部已读站。

按距 $o$ 的二幂带 $r\le |\cdot-o|_\infty<2r$ 分解 $C_+$，先取 $n/2\le r\le c_0R$，$c_0$ 充分小。$x< R$，故 $x\le y^2/R$。每带落在零层宽 $O(h)$ 的条中，$h=\lceil r^2/R\rceil\asymp r^2/R$。以 $O(r/h)$ 只半宽 $C h$ 的盒覆盖，逐次读未揭示的部分。给定整张 $\Sigma$ 和所有已读片时，下一片的不同记录使 $\sigma_p$ 的条件均值振幅至多
$$
               C g_n (h/r)^{p_*}(n/r)^{p_*}.                      \tag{2}
$$
确实，给定的站全作共同删点及实场。自由图上可在 $H$ 内补回删边和删点，不能越过 $\Sigma$ 补回另一半空间。小片在底面距离 $O(h)$ 内，依任意实场交叉比和半空间严格贴壁臂，改变它对距离 $c r$ 以外任意记录产生的全变差至多 $C(h/r)^{p_*}$。若 $r\gg n$，取以 $o$ 为心、半宽 $r/4$ 的半盒侧顶壁作中转。此壁的不同记录对 $p$ 点上述小盒壁的条件全变差至多 $C(n/r)^{p_*}$，同样使用贴壁臂，内端扩大至半宽 $C n$ 的半盒。中转壁分隔两端，两个总变差收缩系数相乘。$r\asymp n$ 时省第二步。最后乘小盒磁化振幅即可。对无穷外记录先取有限部分，给定整底面亦可在该半空间的有限盒耗尽中使用相同界。任意外壁下的局部极限一致由任意实场交叉比和全格接线臂得到。

剩下距 $o$ 至少 $cR$ 的全部站一次给定，用第二端的贴壁臂得预测振幅至多 $C g_n(n/R)^{p_*}$。于是按条件均值的鞅差正交，
$$
   E(f-f_0)^2\le
      C G(n)\left[
         (n/R)^{2p_*}+\sum_r (r/h)(h/r)^{2p_*}(n/r)^{2p_*}
             \right]\le C' G(n)(n/R)^{2p_*-1}.
$$
和式中每项至多为 $C (n/R)^{2p_*-1}n/r$。由 $E f^2-E f_0^2=E(f-f_0)^2$ 得 (1)。

## 有号的预测差平方

先取充分大的有限自由盒，关于 $t=0$ 反射对称。零层盘内图样为 $a$，其余为 $c$，$T(a,c)=\sqrt{\Pr(a,c)}$。$b$ 记录 $\Sigma$ 中 $t>0$ 的全部站及
$$
              U_* = U\cup\{t=0,x=m\}
$$
上的零层站。$d$ 用镜像编号记录下半，**两侧共用**同一零层图样。于是 $b,d$ 合起来是 $\mathcal B$。有非负实矩阵 $K,L$ 使
$$
    Y_b(a,c)=T(a,c)\Pr(b\mid a,c)=K(a,b)L(c,b),\qquad T=K L^t .
$$
证明与 02 [半球分解 (3)](../../20261211-ising-c4-02-entropy/glide/hemisphere.md#分解与跨键)相同。给定零层后上下独立同律，$T$ 的逐项根号留下零层 Gibbs 指数的一半和上半空间的一份配分。指定 $b$ 后右半 $x>m$ 余下的求和只读 $a,b$，左半只读 $c,b$，因为分配到另一边的零层站都已在 $U_*$ 上复制。$x=m$ 站全已指定，零层上直达另一侧的键也已被切断。复制站与原图样是否一致的两个指标分别放进 $K,L$。

置 $P=K^t K$，$Q=L^t L$，$F=\operatorname{diag}(a_p)$，$X_*=K^t F K$，$\rho=TT^t$。则
$$
       \Pr(b,d)=P_{bd}Q_{bd},\qquad
       f_{bd}=\frac{X_*(b,d)}{P_{bd}}
                        \quad (P_{bd}>0).
$$
$P_{bd}=0$ 时由非负性有 $X_*(b,d)=0$，取比值为零。$P_{bd}>0,Q_{bd}=0$ 时也保持公式定义，虽然这对记录没有联合概率。

对 $\epsilon>0$ 定义
$$
  P_\epsilon=P+\epsilon I,\qquad
  R_\epsilon=P_\epsilon^{-1/2}
         (P_\epsilon^{1/2} Q P_\epsilon^{1/2})^{1/2}
                                          P_\epsilon^{-1/2},\qquad
  f^\epsilon_{bd}=X_*(b,d)/P_\epsilon(b,d)
$$
并继续取 $0/0=0$。$R_\epsilon\succeq0$，满足 $R_\epsilon P_\epsilon R_\epsilon=Q$，不要求其条目同号。则
$$
 \boxed{\begin{aligned}
      \mathcal S &:= E f^2-
            \operatorname{tr}(\sqrt\rho F\sqrt\rho F)\\
       &=\tfrac12\lim_{\epsilon\downarrow0}
          \sum_{b,d,i,j}P_\epsilon(b,d)P_\epsilon(i,j)
                R_\epsilon(b,i)R_\epsilon(d,j)
                          (f^\epsilon_{bd}-f^\epsilon_{ij})^2 .
 \end{aligned}}                                                     \tag{3}
$$
这里 $E f^2$ 只取一次条件均值的平方。证明时把 $K$ 增行成 $K_\epsilon=(K^t,\sqrt\epsilon I)^t$，$F$ 补零。则 $K_\epsilon R_\epsilon K_\epsilon^t$ 半正定且平方恰为 $K_\epsilon Q K_\epsilon^t$。展开右端，两个平方项合为 $\sum_{bd}P_\epsilon(b,d)Q_{bd}(f^\epsilon_{bd})^2$，趋于 $E f^2$。交叉项恰为 $-\operatorname{tr}(R_\epsilon X_* R_\epsilon X_*)$，用增行恒等式和矩阵平方根连续性得 (3)。不逐项去掉奇异的 $R_\epsilon$。

可先令 $\epsilon$ 趋零，再使有限盒趋于无限体积。固定 $R,n$，平方根项由 02 [零层局部权](../../20261211-ising-c4-02-entropy/front/center.md#有限矩阵及判据)连续。$E f^2$ 可先仅给出 $\mathcal B$ 在一只大盒内的站，再给出其余，预测差由任意共同实场下的远端影响一致趋零。故等式也给原模型上的 $\mathcal S$。没有从正半定乘子直接断言 (3) 的符号。

## 线段中点的原格表示

固定一枚单位距归一实际切线 $X$ 和实现它的格距列。以 $N$ 为每个物理单位的格数，$d>0$ 为标记点的物理深度。先固定 $0<\tau\ll1$，取 $n/N\to d$，$R/N\to d/(2\tau)$，再送 $\tau\downarrow0$。用 (1) 与局部一致的二点极限，
$$
  \limsup_{N\to\infty}
   \left|\frac{E f^2}{G(N)}-K_X(2d(1-\tau))\right|
                               \le C_d\tau^{2p_*-1}.                \tag{4}
$$
这一步在每一枚实际切线上只用正距离的二点。$N$ 可按整数单位选取，见[实格距换元](../../20261211-tangent-uniqueness/transport/mesh.md)。

对 $\operatorname{tr}(\sqrt\rho F\sqrt\rho F)$，内盘图强逼近与外部测试的弱极限夹在连续半径稍小、稍大的盘之间。具体地，固定 $\tau$ 后先给 $p$ 加固定小面窗。用 02 [图逼近和外部删除 (4)](../../20261211-ising-c4-02-entropy/glide/disk.md#原格图的两侧逼近)及[配对积分 (6)](../../20261211-ising-c4-02-entropy/front/center.md#固定面窗的图极限)，原格上、下极限分别至多为内盘配对、至少为外盘配对。去窗误差由以 $p$ 为心的固定小盘和[去窗 (5)](../../20261211-ising-c4-02-entropy/front/center.md#从一枚自旋到面窗)控制。

为避免假定盘代数对半径外连续，在此可直接用两枚**同切点**的盘比较，标记在共同坐标 $p=(0,d,0)$。上界取曲率 $c(1+\epsilon)$，下界取 $c(1-\epsilon)$，$c=\tau/d$。同切点在零层边界处的共同接触可先将小盘沿正轴平移 $h$，大盘沿负轴平移 $h$，其中 $h>0$ 远小于两盘半径之差，得到严格内含和外含。送 $h\downarrow0$ 用固定盘上的点波连续性，见[偏心稿 (3)](../orbit.md#轴线变形)。两枚盘均有 02 [精确一阶 (2)](../../20261211-ising-c4-02-entropy/isolate/derivative.md#结果)的展开。先取 $\tau\downarrow0$，再取 $\epsilon\downarrow0$。记 $P_X$ 为 [t16w 线段双原函数 (1)](../../20261211-conformal-locality/light/single.md)，则
$$
 \boxed{\qquad
     \lim_{\tau\downarrow0}\limsup_{N\to\infty}
        \left|\frac{\mathcal S}{\tau G(N)}-8P_X(2d,1/2)\right|
                              =0 .
          \qquad}                                                  \tag{5}
$$
确实 (4) 参考值的一阶为 $-2dK_X'(2d)=2L(d)K_X(2d)$，实际盘的一阶为 $2L(d)K_X(2d)-8P_X(2d,1/2)$。$\tau^{2p_*-1}=o(\tau)$ 是这里使用严格贴壁指数之处。式 (5) 不需要预先识别接触磁维数，也不需要给出整个一份球面切线的条件核收敛。

这给单个 $d$ 上需要控制的具体原格量。按[压力判据 (1)–(2)](../pressure.md)，若每个 $X$ 至少一处 $d$ 满足 $\mathcal S/(\tau G(N))$ 在上述次序下的上极限至多 $2K_X(2d)(2L(d)-I(d))$，则得完整 C。未取得此上盖。特别不能将 (3) 中非负的平方单独用作压力符号。

## 恢复整条线段

不局限中点，固定 $d,e>0$，$r=d+e$，$w=e/r$。取同轴格点 $p_d,p_e$，深度除 $N$ 后分别趋于 $d,e$。先固定 $c>0$ 充分小，令
$$
            R/N\to 1/(2c),\qquad m=\lfloor c d e N\rfloor .
$$
两点用同一盘和同一分隔面，记 $F_d,F_e$ 为对角自旋。用 (3) 的极化，定义
$$
       \mathcal S(d,e)=E[f_d f_e]
          -\operatorname{tr}(\sqrt\rho F_d\sqrt\rho F_e).
$$
即在右侧把平方换成两份差的乘积。此处 $d,e$ 仅表示深度，壳指标可改名。则
$$
  \boxed{\qquad
      \lim_{c\downarrow0}\limsup_{N\to\infty}
        \left|\frac{\mathcal S(d,e)}{c G(N)}
                        -4r P_X(r,w)\right|=0 .
         \qquad}                                                   \tag{6}
$$
给定任意 $r>0,0<w<1$ 可用 $d=r(1-w),e=rw$。常数允许依赖固定的两个深度。

对 $\Sigma$ 上的两点预测先按镜像配对，得格距为两深度之和减 $2m$ 的轴二点。给出其它记录只多出两份预测鞅差的配对，(1) 的证明仍各自适用。确实 $m$ 与各自深度平方除 $2R$ 都相差至多固定倍数，$C_+$ 离 $o$ 至少 $c_{d,e}N$，同一半盒估计和二幂求和照用。故由 Cauchy，归一后的额外交叉项为 $O_{d,e}(c^{2p_*-1})$。从而参考值为 $K_X(r-2cde)+o(c)$。

对实际盘以两点之和、差极化 02 [内盘一阶 (1)](../../20261211-ising-c4-02-entropy/isolate/derivative.md#结果)。两份窗可同时去掉，因为平方根配对给半范数，固定小盘上分别去窗的误差可相加。前节同切点夹逼也逐一用于和、差。单侧热波交叉型写为 $q(d,e)=\langle\sqrt Q\psi_d,\sqrt Q\psi_e\rangle$。这里两波各由同一实点波沿楔作四分之一次幂得到，时间反射不动它们。以 $\partial_M$ 的磁质量导数作参考，给
$$
 \begin{aligned}
   q_{\rm der}(d,e)
     &=d e\langle \psi_d, a\psi_e\rangle
       =-\tfrac12 d e K_X'(r),\\
   q_{\rm der}(d,e)-q(d,e)
     &=2\sqrt\pi\int_0^\infty \sqrt{b/r}\,e^{-rb}
                    D_X(d/(4b),e/(4b))\,db
       =r P_X(r,w).
 \end{aligned}
$$
$a,b$ 此处为两光动量。首式由 $a+b$ 为能量及对称性，次式由 02 [偏心稿 (4)](../../20261211-ising-c4-02-entropy/isolate/cap.md#一阶压力及上盖展开)的横动量 Gaussian 积分和 [t16w 单线段 (1)](../../20261211-conformal-locality/light/single.md) 换元 $b=r l$。故实际盘的交叉项为 $K_X(r)+4c q(d,e)+o(c)$，相减得到 (6)。$d=e$ 时用 $c=\tau/d$ 恰回到 (5)。

尤其，若 (3) 的每份这样的交叉和都在 $o(cG(N))$ 精度内消失，就有单条实际切线的双原函数恒零。对所有切线取得这一结论时，可另按 [t16w 单切线选择](../../20261211-conformal-locality/light/selection.md)的前件推出完整 C。本页没有由单个对角测试推断整个交叉和消失。
