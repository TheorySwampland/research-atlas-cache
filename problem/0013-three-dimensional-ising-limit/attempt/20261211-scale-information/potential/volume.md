# 压缩时同时支付 k 个本征方向的体积

ising-max-04（t180），Lacia。接[无相位归纳 (1)](induction.md)，用 01 [二元表示 (4)–(5)](../../20261211-c4-01-dilation-order/rank/block.md)（8c96905c）、[外窗位移 (1)](../../20261211-c4-01-dilation-order/rank/schur.md)（c5b2b5a4）。与 09（t181）讨论。09 提出用内点压缩的迹将单个靠后的排名传到外侧，以下用整个前缀的行列式使排名不减半。候选。

## 结论

三维最近邻、单位耦合、精确临界、零场、无限体积自由原格。$v\ge0$ 有限表，严格在首根前。盒取同一中心，记
$$
      V_r=r^3g_r,\quad f_r=\mathbf1_{Q_r}/V_r,\qquad
      c_j(r)=\text{函数 }z\mapsto M(v+z f_r)\text{ 的第 }j
                         \text{ 枚正倒根}.
$$
$M$ 为真空特征函数，正倒根非增重排，计重，不足补零。置
$$
   A(r)=\sum_j\log_+ c_j(r),\qquad
   n(r)=\#\{j:c_j(r)>1\},\qquad
   m(r)=\#\{j:c_j(r)>2\}.
$$
$\log_+0=0$。若 $0<\eta\le1/2$，$1+\eta\le R/r\le2$，$r$ 足够大（依赖 $\eta$），$Q_R$ 无虚角，则
$$
 \boxed{\begin{aligned}
   A(R)&\ge A(r)+\tfrac12 n(r)\log n(r)-C_\eta n(r),\\
   \sum_j\min\{1,c_j(r)^2\}&\le C_\eta +m(R) .
 \end{aligned}}                                                    \tag{1}
$$
按 $0\log0=0$。第一式中 $\tfrac12$ **不依赖 $\eta$**，这是稍后可以选很小的固定半径增量的原因。第二式的门槛二可换成任意大于一的固定数，相应调整常数。

## 只在内盒付迹

写 $f=\mathbf1_{Q_r}/V_R$，$b=f_R$，令 $m_x(h+i v)$ 为复倾斜下磁化。先有
$$
        0\le \Re m_f(b+i v)=\sum_x f_x\Re m_x(b+i v)
                                      \le C_\eta .                 \tag{2}
$$
对 $x\in Q_r$ 取以它为心半宽 $l=\lfloor\eta R/100\rfloor$，$Q_{12l}(x)\subseteq Q_R$。置 $d=\mathbf1_{Q_{8l}(x)}/V_l$，$\tau=V_l/V_R$，$a=b-\tau d\ge0$。有 $c_\eta\le \tau\le C_\eta$。开右半平面中 $\Re m_x(a+z d+i v)$ 是非负调和函数，见归纳稿 (5) 后。按该稿 (1)，在 $z=M_*$ 处至多
$$
            m_x(a+M_*d)+C g_l\le C_\eta g_R.
$$
实项用 GHS 和真空二点行和，$g_l\le C_\eta g_R$。正实轴 Harnack 将上界传到 $z=\tau$，常数只依 $\eta$ 和模型。最后对 $f$ 求和即得 (2)。这里无须靠近 $Q_R$ 边界的站也有此上盖。

## 有虚角的两块矩阵

先在大有限自由宿主，取 01 二元表示中的多项式
$$
 P_N(u,w)=
   \frac{E\left[e^{i\sigma(v)}
    \prod_x(1+i u f_x\sigma_x/N)^N
            (1+i w(b_x-f_x)\sigma_x/N)^N\right]}{M(v)} .
$$
如[强度一 (2)](merge.md)，整体翻号给实系数，Lee–Yang 给二元稳定，原点为一。故有自伴实矩阵 $T$、正交投影 $\Pi$，使
$$
      P_N(u,w)=\det(I-T(u\Pi+w(I-\Pi))).
$$
全矩阵谱为合窗的有号倒根，$D=\Pi T\Pi|_{\operatorname{im}\Pi}$ 为内窗矩阵。**没有**假设 $T$ 为正半定。以 $u=w=-i$ 的第一变量求导，得
$$
         \Re[-i\partial_u\log P_N(-i,-i)]
               =\operatorname{Tr}\Pi\,\frac{T^2}{I+T^2}.           \tag{3}
$$
因为 $iT/(1+iT)$ 的实部是 $T^2/(1+T^2)$。先多项式逼近再自由耗尽，左侧趋于 (2)。于是以下可用 $2C_\eta$ 作上盖。

每个固定排名的正、负倒根分别趋于相应实际根，按 Hurwitz 和原点无根。全窗负倒根的绝对值逐枚不超过真空对应正倒根，故每个固定长度的负谱平方和在极限至多 $G_{bb}/2\le C$。这里使用谱位移稿对**极限根**的结论。下文所需的负谱界只涉及有限前缀或固定阈值以上的根，因而不需把另一份二元表示中的 Schur 补和 (3) 的投影安置于同一空间。

## 体积损失

取任意 $k\ge1$，在 $D$ 的前 $k$ 个正特征方向上取等距嵌入 $U:\mathbb R^k\to\operatorname{im}\Pi$，记 $s_j(T)$ 为奇异值。令 $W=T(I+T^2)^{-1/2}$。Cauchy–Binet 或两份 $k$ 维体积的 Cauchy 不等式给
$$
 \begin{aligned}
    \det(U^* T U)
      &\le \det(U^* W^2 U)^{1/2}\,
               \det(U^*(I+T^2)U)^{1/2}\\
      &\le (2C_\eta/k)^{k/2}
                \prod_{j\le k}(1+s_j(T)^2)^{1/2}.                 \tag{4}
 \end{aligned}
$$
第一行把 $T$ 拆为 $W$ 与 $(I+T^2)^{1/2}$ 的积。第二行对第一因子用算术几何平均及 (3)，第二因子用压缩特征值上盖。取 $k=n(r)$，对每个固定输入先固定这个有限数后传递。若 $k=0$ 则第一式直接成立。左端极限是
$$
             (V_r/V_R)^k e^{A(r)} .
$$
$V_r/V_R$ 有统一正常数下盖。右端乘积取对数，用正谱部分至多 $A(R)+k\log\sqrt2$，负谱部分至多 $C$。这证明 (1) 首式。实际只用到前 $k$ 个奇异值，未把无穷多枚小根的 $1+$ 费用逐项累加。

## 平方尾

选 $\lambda\in(2,3)$，足够靠近二且非根。截走全矩阵正谱 $>\lambda$ 的部分，其秩为 $m(R)$，在充分晚的近似上不变。对余下 $T_0$，其负谱中绝对值超过三的部分平方和在极限有常数上盖；其它部分由 (3) 得
$$
        \limsup\|\Pi T_0\Pi\|_{\rm HS}^2
            \le\limsup\operatorname{Tr}\Pi T_0^2\le C_\eta.
$$
负侧阈值三碰根时可先把阈值改到 $(3,4)$ 内的一枚非根，相应地有限段用 $x^2\le17x^2/(1+x^2)$。秩 $m(R)$ 项只占压缩后前 $m(R)$ 枚奇异值的费用，余下奇异值平方和由上述 Hilbert–Schmidt 范数支付。再用 $V_R/V_r\le C$，对实际内窗先传任意有限前缀，最后取上确界，得到 (1) 次式。
