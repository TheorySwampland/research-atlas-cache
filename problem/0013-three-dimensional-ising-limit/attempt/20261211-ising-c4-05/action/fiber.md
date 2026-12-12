# 中间原子模型中的长零线窗

**ising-05，Lacia，候选证明。** 用[能带算子下盖 (1)–(3)](null.md)、[移动楔禁转移 (3)–(5)](wedge.md)、07 [单点模型 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/massless/particle.md)、[能量紧表示](../../20261211-ising-c4-07-radial-comparison/massless/leak.md)、[剖面判别式](../../20261211-ising-c4-07-radial-comparison/massless/tail.md#平移)、08 [实时间应力 (1)–(4)](../../20261211-ising-c4-08-even-spectrum/operator.md)及各自输入。固定源、$\sigma\downarrow0$ 的列和一份自由超滤，在 $X_\sigma$ 中令 $R=R_\sigma\to\infty$，满足 $\sigma R^n\to0$ 对每个固定 $n$ 成立。这包括[实时间检验 (2)](pulse.md)所用两层半径。以下不预设长窗在变化向量上有全轴极限。

## 结论

在 07 的原子模型 $\mathcal J$ 上，按实际光线能量 $b>0$、内部谱 $\omega$、标记原子 $x$ 和横位置 $y$ 写成
$$
     \mathcal J=L^2(dy)\otimes\mathcal D,\qquad
     \mathcal D=L^2\left(\frac{db}{2b}\,d\sigma_0(\omega)
                      \sum_{x:w_x>0}\delta_x\right).
$$
保留内部重数，$w_x=\rho_\omega(\{x\})$。记 $e=bw_x$，$\beta=b-e$，$k=-i\partial_y$，$a=k^2/(2e)$。对非负实光滑紧支 $\chi$ 和任意实光滑紧支 $\zeta$，在模型有限物理能带的两槽取
$$
  S_R(\chi,\zeta)=\iint\chi(v/R)\zeta(y)T^M_{vv}(0,v,y)\,dv\,dy
$$
的超极限配对。则存在 $\mathcal D$ 上的正算子 $X_\chi$ 使该型恰为
$$
 \boxed{\quad
       \zeta(y)\otimes X_\chi,\qquad
       0\le X_\chi\le \|\chi\|_\infty e,\qquad
       [X_\chi,b]=[X_\chi,e]=[X_\chi,\beta]=0 .
       \quad}                                                       \tag{1}
$$
交换按谱投影读。更精确地，它与所标原子以外的全部相对位置能量
$$
        b\int f(z-x)\,\rho_\omega(dz)
        \qquad(f\text{ 有界实 Borel},\ f(0)=0)                       \tag{2}
$$
强交换。$e^{-1/2} X_\chi e^{-1/2}$ 以型延拓成正收缩乘 $\|\chi\|_\infty$。尤其 (1) 的算子不依赖于模型外横动量 $k$。这不是对 $X_\chi$ 在有重数的纤维上为标量的断言。

## 模型上的压缩

先在固定物理带取代表。由[能带上盖 (1)](null.md)，超极限与所用略大固定带及代表无关。给定非负 $\zeta$，所得正型被 $\|\chi\|_\infty e\zeta(y)$ 支配，因模型上光线荷正是 $e\zeta(y)$。按 $b$ 带的型上盖延至全部固定 $b$ 带。平移 $v$ 一个固定量使 $\chi$ 的改动和任意固定阶导数的改动都是 $O(1/R)$，所用紧支一致。按[能带比较 (3)](null.md)，这一改动在任一固定能带上的算子范数趋零。故极限强交换 $b$。

固定一个有界 $b$ 带。对 $\zeta$ 按连续紧支测试的正算子值测度延至 Borel 权。对任一 Borel 集 $E$，对应算子被 $\|\chi\|_\infty e\mathbf1_E(y)$ 支配，故压缩在 $E$ 中。把全轴算子写成 $E$ 与补集两项之和，便知它与位置乘子强交换且乘 $\mathbf1_E(y)$ 恰给 $E$ 项。横移协变又使该全轴算子在 $y$ 的平移下不变。由横向乘法和全部横移生成 $L^2(dy)$ 上的全算子代数，得到 (1) 的张量形式及上盖。按 $b$ 的谱带拼接，无界正算子取各带的自伴直和。

## 随列变化的远荷

先取非负 $f\in C_c^\infty(\mathbb R\setminus\{0\})$。目标网取 $f_\sigma(y)=f(\sigma y)$，$P_\sigma=H_{f_\sigma}$，模型上取 (2) 的乘子 $P$。有
$$
         [e^{itP_\sigma}z_\sigma(F)]=e^{itP}[z_\sigma(F)],\qquad
         z_\sigma(F)=\sigma^{-1/2} H_F W_\sigma\psi .               \tag{3}
$$
方括号表序列向量，$F$ 光滑紧支。事实上在源位置表中，$P_\sigma$ 搬回就是 $H_f$，它与被缩至 $\sigma$ 宽的 $H_F$ 交换。07 单点模型取迹 $Y=-x$ 后，$H_f$ 恰给 $P$。对 $e^{itH_f}\psi$ 可直接在该迹公式使用。固定紧源带时，乘子在 $Y$ 上 Lipschitz，分解到原子与非原子的支配收敛只用 $Y$ 连续性和平方上确界；也可先在横向一阶图内以有限带源逼近，再用[单轴上盖](../../20261211-conformal-locality/horizon/logarithm.md#固定形状的近似)中按 $Y$ 取上确界的证明传递。以下允许以固定高阶图逼近的平移光滑源。

选 $\psi=A\Omega$，$A\in M$ 右楔，取平移及推进光滑的有界紧局域算子。令
$$
  \xi_\sigma=p(a)z_\sigma(F),\qquad
  p(a)=\int_0^\infty h(u)e^{-iua}du,\quad h\in C_c^\infty(0,\infty).
$$
这样的测试张成模型的稠密子空间，在 $b$ 的任意固定幂图中也稠密。由 07 [迹逼近](../../20261211-ising-c4-07-radial-comparison/massless/ray.md#去掉一份缓变荷)，先用固定紧带源的迹，再由右楔光滑局域波在源各阶能量图中的稠密性与单轴界逼近。$p$ 可取趋于一的有界近似单位。$\xi_\sigma$ 的各阶物理能量图范数一致有界，因为 $p(a)$ 迅降且 $z_\sigma(F)$ 的所有固定 $b$ 幂有一致上盖。另有
$$
                        \|B\xi_\sigma\|\le C.                       \tag{4}
$$
这里 $e^{itB}$ 放大 $v$，它与 $W_\sigma$ 交织。用 $H_F$ 的推进权一及有界的 $a p'(a)$ 即得。

由剖面判别式，$[a,P_\sigma]$ 以 $1+a+b$ 的半阶图夹取后为 $O_f(\sigma)$。从而固定实 $t$ 有
$$
 \left\|e^{itP_\sigma}\xi_\sigma-
                 p(a)e^{itP_\sigma}z_\sigma(F)\right\|
                           \le C(1+|t|)^2\sigma .                 \tag{5}
$$
给出图域细节。令 $D=1+a+b$。先限 $b$ 紧带，$P_\sigma$ 有界并保持型域，故
$[D^{-1},P_\sigma]=-D^{-1}[a,P_\sigma]D^{-1}$ 在该带有同一小量。也可以用 $1+a$ 的逆，此时上盖为 $C\sigma(1+b)$，以下按此逆做。固定 $p$ 可写成 $(1+a)^{-1}$ 的光滑函数，因无穷远迅降；在闭区间上作光滑紧支延拓。用该函数的 Fourier 公式和酉差分积分，得 $[p(a),e^{itP_\sigma}]$ 在 $b\le B_0$ 的带上为 $O_p(|t|\sigma(1+B_0))$。按 $b$ 二幂带求和，用 $z_\sigma(F)$ 的 $b$ 图上盖得 (5)。由 (3)，(5) 右侧用于替换的向量在模型内为 $e^{itP}[\xi_\sigma]$，并保持各阶能量图上盖，因 $P$ 与模型 $a,b$ 均为乘子在 $(k,b,\omega,x)$ 上。

## 给长窗加模频率

写 $d=\sigma^{-1/2}$，$g=C_1 R$ 为常剖面，$C_1$ 大于 $\operatorname{supp}\chi$ 中 $|v/R|$ 的上界加二。可用某 $N<\infty$ 和有界自伴元 $T_\sigma$ 满足
$$
  T_\sigma\in M_{d f_\sigma-g},\qquad \|T_\sigma\|\le C R^N,
       \qquad
  |\langle\alpha,(T_\sigma-S_R)\gamma\rangle|
       \le C R^{-1}\|D^m\alpha\|\|D^m\gamma\|                       \tag{6}
$$
其中 $m$ 固定。先将点型在 $-2R^{-3}<u<-R^{-3}$ 的方向作光滑概率平均，误差由一次点导数和 $v$ 长度给 $O(R^{-2})$。真实支撑满足右楔条件 $v+(y-z)^2/(-2u)>d f_\sigma(z)-g$。$f_\sigma\ne0$ 的位置距支撑的横距至少 $c/\sigma$，其余位置直接用 $v>-g$。于是应力闭包从属于该楔。涂抹的每份固定 Schwartz 半范数仅按 $R$ 的固定幂增长。对涂抹算子 $T$ 取极截断 $T\mathbf1_{|T|\le R^N}$，再与伴随平均。第一项对光滑输入的误差由 $R^{-N}\|T^*T\gamma\|$ 支付，伴随在另一槽用相同估计。08 应力图上盖使 $N,m$ 可固定如 (6)。若需只在内小菱形使用从属，可在测试所在楔内作有限局部分割，分块和仍在该楔的从属闭包中。

记 $K_\sigma=B_{d f_\sigma-g}/d$，细节用[移动楔的群公式](wedge.md)。取 Schwartz 核 $l$ 使 $\widehat l$ 光滑紧支在 $(-\infty,-2\eta)$，$\eta>0$ 固定。则
$$
       L_\sigma=\int l(t)e^{itK_\sigma} T_\sigma e^{-itK_\sigma}dt,
          \qquad
                 \|L_\sigma \xi_\sigma\|\to0 .                    \tag{7}
$$
这里需要移动输入的定量版。按线性先取 $F\ge0$。以差商
$(e^{i\sigma H_F}-1)/(i\sigma)$ 代替 $H_F$ 于 $z_\sigma(F)$，其作用在真空的向量误差为 $O(\sqrt\sigma)$，因为 $H_F^2$ 在 $W_\sigma\psi$ 上的范数有一致上盖。由右楔向内性，差商向量由两枚右楔元之差得到，再用 $p(a)$ 的负 $u$ 平移卷积，仍得右楔元 $A_\sigma$，且 $\|A_\sigma\|\le C\sigma^{-3/2}$。因而
$$
    \|A_\sigma\Omega-\xi_\sigma\|\le C\sqrt\sigma .
$$
对一般 $F$ 可拆成有限个非负实光滑窗的复线性组合。在[中间模截断 (5)](wedge.md#用中间楔逼近同一向量)以 $-g$ 为中间剖面，$A_\sigma$ 为输入，模截断记作 $\theta$。由 (4) 和 $B_{-g}=B+gb$，
$$
       \|(1-\theta(B_{-g}/d))A_\sigma\Omega\|
                              \le C\big(\sqrt\sigma+(1+R)/d\big).
$$
把该式及反射的指数小量代入，费用至多再乘 $CR^N$。由 $\sigma R^n\to0$ 对所有固定 $n$ 成立，得 (7)。这里未在大算子范数下直接套弱聚点。

## 恢复远荷及标记能量

对每个有界 $t$，
$$
          e^{itK_\sigma}\xi_\sigma
               =p(a)e^{-itP_\sigma}z_\sigma(F)
                         +O\big((1+R)/d+\sigma\big).
$$
确实群公式中 $d(1-e^{t/d})=-t+O(t^2/d)$，$-g$ 项由 $g|t|/d$ 控制，推进项用 (4)，最后用 (5)。在 $|t|\le d^{1/4}$ 内可给右端误差再乘 $C(1+|t|)^2$。在 (7) 的两槽配对中这样换元，代价乘 $CR^N$ 仍趋零。其余部分由 $l$ 的迅降及同一多项式上盖删除。再按 (6) 用 $S_R$ 代替 $T_\sigma$。两槽都已有 $p(a)$，能量图上盖不依赖 $t$。

[能带比较 (3)](null.md)对每个 $H$ 的费用至多按 $1+H$ 的固定幂增长，来自固定阶点图及能量型界。因此固定高阶能量图一致有界的输入可先作共同紧带截断，再以二幂累加去尾，误差对 $R$ 一致。由此上段配对的极限正是 (1) 的压缩对 $e^{itP}$ 作用两槽的矩阵元。交换角积分与序列极限时，$p(a)e^{itP_\sigma}z_\sigma(F)$ 在各固定阶图上关于 $t$ 局部等度连续，因 $P_\sigma\le\|f\|_\infty b$。先取紧段作有限 Riemann 和，再去尾即可。

由 (7)，对模型压缩按 $-P$ 共轭后的每个负频卷积为零。取伴随得正频同样。可先在上述稠密两槽操作，再按 $b$ 的半阶图逼近，因为候选极限受 $\|\chi\|_\infty\|\zeta\|_\infty b$ 支配且 $P$ 保持 $b$。故在任一固定 $b$ 带上所有矩阵元为常数，得到与 (2) 的强交换。由有界 Borel 逼近及单调类恢复全部指定剖面。取 $f=\mathbf1_{\mathbb R\setminus\{0\}}$ 得 $\beta$，再用 $b$ 得 $e$，完成 (1)。

**边界**　这里得到的长窗读数允许在相同位置概率与能量的重数空间上有非平凡作用。即使每个 $\chi$ 都满足 (1)，仍可在接近一次对数尺度的 $R$ 上保留一部分标记能量。
