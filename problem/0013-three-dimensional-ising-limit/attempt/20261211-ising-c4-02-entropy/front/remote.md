# 盘外远磁点的四分之一模范数及无穷远荷

Lacia，`ising-02`。三维最近邻、单位耦合、精确临界、零场、无限体积自由态。沿用[原格中心 (1)–(6)](center.md)、t16w [真实平面的分歧臂 (1)](../../20261211-conformal-locality/choice/comparison/arm.md)、t16v [任意实背景交叉比 (3)](../../20261211-tangent-uniqueness/box/posterior.md)、[有号图样首项 (1)](../../20261211-tangent-uniqueness/higher/signed.md)、[远端响应 (2)](../../20261211-tangent-uniqueness/transport/charge.md)及[严格滑动幂 (2)](../../20261211-tangent-uniqueness/rigidity/upper.md)的候选前提。只在原格证明。常数在下列半径和图样上一致。

## 远点和无穷远

取零层半径 $R\ge1$ 的开圆盘 $A=I_R$，补集 $C$。在外部边际二次空间 $H_C=L^2(\pi_C)$ 和盘内计数空间间用真空矩阵 $T(a,c)=\sqrt{\pi(a\mid c)}$，记 $\rho=TT^*,\ \rho_C=T^*T$，令 $M$ 为盘心自旋对角矩阵。半范数和有号矩阵取为
$$
 \begin{aligned}
   N_C(Y)&=\|\rho_C^{1/4}Y\rho_C^{1/4}\|_{\rm HS},\\
   V_R(Y)&=\rho^{-1/4} T Y T^*\rho^{-1/4},\qquad
   X_R=\rho^{1/4}M\rho^{1/4}/g_R,\qquad \|X_R\|_{\rm HS}^2=\Gamma_R .
 \end{aligned}
$$
$Y$ 是外部实有界乘法。负幂在零谱取零。奇异值分解给 $\|V_R(Y)\|_{\rm HS}=N_C(Y)$ 和 $\langle X_R,V_R(Y)\rangle_{\rm HS}=E[\sigma_0Y]/g_R$。令 $W_{ab}$ 为[中心稿的局部权](center.md#有限矩阵及判据)，$\ell$ 为上述远端响应稿 (2) 的线性泛函。写
$$
       S_R(a,b)=\ell(W_{ab}),\qquad
       Z_R=g_R\rho^{-1/4} S_R\rho^{-1/4},\qquad
                         \Xi_R=\|Z_R\|_{\rm HS}^2.
$$
对零层上 $L=|y|_\infty\ge C_0 R$、$G(y)=E[\sigma_0\sigma_y]$，有某个 $\nu>0$ 使
$$
 \boxed{\begin{aligned}
    \left\|\frac{g_R}{G(y)}V_R(\sigma_y)-Z_R\right\|_{\rm HS}
              &\le C(R/L)^\nu,\\
    \frac1{\sqrt{\Gamma_R}}\le \sqrt{\Xi_R}&\le C,\qquad
                           \langle X_R,Z_R\rangle_{\rm HS}=1 .
 \end{aligned}}                                                       \tag{1}
$$
特别地 $N_C(\sigma_y)\asymp G(y)/g_R$，原格 $\Gamma_R$ 有一致正常数下盖。这里的远点是一枚真自旋，未作平滑。固定 $R$ 时矩阵维数有限，但 (1) 的余量不含最小正特征值。按[原格中心 (1)](center.md)，$\limsup_R\Xi_R\le1$ 足以给出完整 C。未取得这个常数一。

## 两个面区的条件赔率

所有方盒按最大范数取。将零层分成 $A,F,B$ 三份。考虑两种取法。

* 单环，$F$ 从盘外取半宽 $s$ 方片以内的全部记录，$s\ge C_0 R$。$B$ 为余下的整个外部。
* 双孔，$B$ 为 $y$ 附近半宽 $h\ge1$ 的方片，$F$ 为其余，$L\ge C_0\max(R,h)$。

给出 $F=f$，写
$$
        d(f)=\sup_{a,b}
          \left|\log\frac{\pi(a,b\mid f)}
                             {\pi(a\mid f)\pi(b\mid f)}\right|,
     \qquad
        p(r,t)=\frac r t\frac{g_t}{g_r}.
$$
无限组以条件密度和本质上确界读。则 $d(f)\le C$，而且
$$
 \boxed{\qquad
         E d(F)\ \le\
           \begin{cases}
             C p(R,s)&\text{单环},\\
             C p(R,L)p(h,L)&\text{双孔}.
           \end{cases}
          \qquad}                                                    \tag{2}
$$
关键是平均要取真实平面律，不能只用固定底面的自由壁臂。

先在反射对称的大有限自由盒中做，所有下述环带都在盒中。给定 $f$，取端点图样 $(a,b),(a',b')$。两份独立条件样本的配分积与交叉积 $(a,b'),(a',b)$ 比较。共同的平面 $f$ 上没有分歧。对每对自旋按相同和不同分域，在相同域和分歧域各使用双倍键的实 FK 展开。带固定端点时，碰到指定自旋的实簇只准取指定颜色，若同簇有矛盾颜色则该项为零。没有从 $A$ 到 $B$ 的分歧实连接时，翻转所有碰 $B$ 的分歧簇，恰交换 $b,b'$，逐项保重量。因而两积之差的绝对值至多为各自总质量乘相应连接概率之和。两积之比有共同上下盖，由实背景交叉比。故对数交叉比绝对值至多为四端图样所涉两连接概率之和乘共同常数。再对另外两份端点图样平均，即可上盖 $d(f)$。具体若对数交叉比一致不超过 $a_*$，将交叉乘积的不等式对 $a',b'$ 求和就给 $d(f)\le a_*$。

任何这样的连接必在上、下半空间之一通过。沿路径取最后离开 $A$ 后首次抵达 $B$ 的一段，中间平面已给成一致域。单环时在开半空间取以原点为心、半宽 $4R$ 至 $\lfloor s/4\rfloor$ 的闭半环，必须有一段分歧实路径穿过。双孔时取以两孔为心、内半宽 $4R,4h$、外半宽 $\lfloor L/8\rfloor$ 的两份半环，两处均须穿过。取 $C_0$ 足够大，取整对尺度无影响。

给定任意完整真面图样 $\xi$ 延伸 $f$。将上半空间两份样本的底面都改成 $\xi$。所读一份或两份半环内全部自旋的联合密度只变共同常数倍。确实可逐份样本、逐端比较。改变近端 $A$ 时，所有被读半环与该端距离至少 $cR$，而 $A$ 直径至多 $2R$。双孔的另一端同理。单环的无界外端用整个被读半环作有界的一端。每步按共同实背景的交叉比，先固定其余底面，再分别取两种图样，确切给出概率比上盖。实边只取内部边的独立取键币，无额外费用。下半空间同理。

于是 $d(f)$ 至多为共同常数乘给定 $\xi$ 后两份同底面上半空间样本的所需半环穿越概率。右侧可取 $\xi$ 在给定 $f$ 后的真实条件平均。再平均掉 $f$，恰得真实折叠的臂。双孔时两处事件各只读原样本中相应半环及其反射和内部取键币。两份支撑的直径和间隔均按 $L$ 计，按实背景交叉比，联合概率至多为两个边际概率的常数倍。先送自由盒到全格，穿越为局部事件，应用真实平面分歧臂 (1) 即得 (2)。

为明确无限记录的极限，单环中 $f$ 有限，可先只留 $B$ 内任意有限记录，端点密度的共同上下盖在投影后不变，再作鞅极限。双孔中 $A,B$ 有限，以下通过有限记录处理。

取 $F_n$ 为零层半宽 $n$ 方片挖去 $A,B$，$n$ 远大于 $L$。在有限大盒中给定 $F_n=f_n$ 后先**另给两份样本同一个**余下平面 $e$。此时得到上面的同底面结论。去掉 $e$ 时，任意联合图样 $(a,b)$ 的条件概率关于 $e$ 的比在 $\exp(\pm C g_n/g_L)$ 内，由给定 $f_n$ 后的实背景远端赔率，因两孔全在半径 $2L$ 以内。故 $d(f_n)$ 至多为 $E[d(f_n,e)\mid f_n]+C g_n/g_L$，将联合和两边际的三个对数分别比较即可。对 $f_n$ 平均后先送自由盒到无穷，再送 $n$ 到无穷。有限图样的条件概率按鞅收敛，有限能保证严格正。这样得到 (2)，无额外绕行项。

## 乘法鞅差的平方代价

写 $C=F\cup B$，$D$ 是只读 $C$ 的实有界函数，满足 $E[D\mid F]=0$。则
$$
 \boxed{\qquad
       \|T D T^*\|_1\le C\|D\|_\infty E d(F),\qquad
       N_C(D)^2\le C\|D\|_\infty^2 E d(F) .
       \qquad}                                                      \tag{3}
$$
事实上把 $T$ 的每一列 $v(f,b)$ 换为 $v(f)=(\sqrt{\pi(a\mid f)})_a$。两者均为单位列，二次距离至多 $C d(f)$，因 $d(f)$ 有共同上盖。于是
$$
      T D T^*= E[D(|v(F,B)\rangle\langle v(F,B)|
                               - |v(F)\rangle\langle v(F)|)] .
$$
单位向量的秩一矩阵差的迹范数至多为两倍二次距离。第二式用 $\|\sqrt{\rho_C}D\sqrt{\rho_C}\|_1=\|T D T^*\|_1$，在 $N_C(D)^2$ 的另一槽付 $\|D\|_\infty$。这个步骤保留臂的一次平均，无须对局部环境取二次平均。

## 开环再缩孔

记 $F_s$ 为单环读数，$Y_s=E[\sigma_y\mid F_s]$，$C_0R\le s\le L/C_0$。远端响应或单臂加相对混合给
$$
                  \|Y_s\|_\infty\le C G(y)/g_s .
$$
对 $s\le t\le2s$ 在此范围内，$Y_t-Y_s$ 是 (3) 的鞅差，而 $N_C(Y_{C_0R})\le C G(y)/g_R$。因此
$$
   \frac{g_R}{G(y)} N_C(Y_t-Y_s)
          \le C\frac{g_R}{g_s}\sqrt{p(R,s)}
          \le C(R/s)^\omega,\qquad \omega=(1-\beta)/2>0,            \tag{4}
$$
这里 $g_r/g_s\le C(s/r)^\beta$ 对 $1\le r\le s$。再把最后一枚 $F_s$ 增至整张 $C$ 只挖去 $y$ 处半宽 $h_0=\lfloor L/C_0\rfloor$ 的方孔。以 $Y^h$ 记给定挖孔后其余盘外记录时的条件均值。$\|Y^h\|_\infty\le Cg_h$ 由孔内完整小盒的全正外壁界。所以从 $Y_{\lfloor L/C_0\rfloor}$ 到 $Y^{h_0}$ 的这一步仍由 (4) 控制，常数允许依赖固定 $C_0$。

对 $h/2\le k\le h$，$Y^k-Y^h$ 取 (3) 的双孔版本。用 $G(y)\asymp g_L^2$，
$$
 \begin{aligned}
      \frac{g_R}{G(y)}N_C(Y^k-Y^h)
       &\le C\frac{g_R g_h}{g_L^2}\sqrt{p(R,L)p(h,L)}
          \le C(R/L)^\omega(h/L)^\omega .
 \end{aligned}
$$
最后从 $h=1$ 直接到 $\sigma_y$，右侧不变。按二幂望远镜，得到对每个上述 $s$ 的
$$
 \boxed{\quad
       \frac{g_R}{G(y)}N_C(\sigma_y-Y_s)\le C(R/s)^\omega ,
           \qquad N_C(\sigma_y)\le C G(y)/g_R .
       \quad}                                                       \tag{5}
$$
$L/R$ 有界时只需缩孔步骤和 $N_C(Y^{h_0})\le Cg_L$。各起始门槛按固定倍数调大即可。

## 远端取极限

令 $H_s(f)=\ell(\mathbf1_{F_s=f})/\Pr(F_s=f)$。按远端响应 (2)，
$$
         \left\|Y_s/G(y)-H_s\right\|_\infty
                      \le C(s/L)^\varepsilon/g_s .
$$
固定 $R$ 和 $s$，$T\sigma_y T^*/G(y)$ 的每个矩阵元收敛到 $S_R(a,b)$。这是因为 $y$ 是零层盘外站，矩阵元为 $E[W_{ab}\sigma_y]/G(y)$。固定 $R$ 的负幂可取到极限中，所以送 $L\to\infty$ 后 (5) 给
$$
       \|Z_R-g_R V_R(H_s)\|_{\rm HS}\le C(R/s)^\omega .
$$
再对有限 $L$ 叠加 (5) 和上确界误差，总代价至多
$$
          C\big((R/s)^\omega+(s/L)^\varepsilon(s/R)^\beta\big).
$$
取 $s\asymp R(L/R)^{\varepsilon/(\varepsilon+\beta+\omega)}$ 得 (1) 首式。配对及上下盖由有限 $y$ 的精确配对和 (5) 即得。固定 $R$ 时 $S_R$ 支在 $\rho$ 的支撑投影内。此处不需要给连续无穷远点先规定一个普通 Hilbert 空间向量。

所用版本为中心稿 `aa36b877d4fc`、真实分歧臂 `b5516f1ac2b3`、实背景交叉比 `2cfa8cc5bc79`、有号图样 `9ab10a0ac2c8`、远端响应 `7a1b44d2d6f3`、滑动幂 `c839f45bd7e7`。
