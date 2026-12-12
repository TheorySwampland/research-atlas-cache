# 有限倍支撑内的三标严格下盖

沿用[镜面重叠稿 (1)–(4)](witness.md)的原格 $f,W,e,v,R,D,T,A,a,Q_z$。使用 05 端[重叠投影 (3)–(5)](../../../20261211-ising-c4-05/third.md)、[有号投影 (1)–(2)](../../higher/signed.md)、t13w [一包磁荷 (3)](../../../20261211-scale-rigidity/capacity/loss.md)、[偶混合](../../thermal/even.md)、10 端[反号单流 (3)](../../../20261211-ising-c4-10-replica-coupling/tilt/speed.md)和各自的候选输入。$q_R=G(0,R e_1)$，$g_R=\sqrt{q_R}$。写
$$
     \ell(F)=\lim_{|o|\to\infty}
                  \frac{E[\sigma_o F]}{G(0,o)},\qquad
     L=\ell(W),\qquad
     \ell_f(F)=\ell(W F)-L E_f F .
$$
无下标的期望均用零场全格。远端点 $o$ 可沿镜面趋于无穷。

## 结论

对每个固定 $D\ge60$，两反号端高度均为 $o(R)$，镜面源 $f\ge0$ 支在 $B_{D R}(0)$ 内。则沿每条这样的原格序列，$R$ 充分大时
$$
      \boxed{\qquad
          c_D\, L\,E_f[T_e T_v]\le -\ell_f(T_e T_v)
                            \le L\, E_f[T_e T_v].
         \qquad}                                                    \tag{1}
$$
上盖由[两腿删除 (3)](../../../20261211-ising-c4-10-replica-coupling/tilt/speed.md#两点正测度和填回其它内场)。下盖允许任意强度，包括硬钉和 $g_R L\to0$。常数对一切固定倍数内的窗统一。若 $L=0$，同一删除式使两端皆为零。以下取 $L>0$。

## 高处重叠的磁响应

以 $M$ 表依赖 $D$ 的固定足够大数，$t=\lfloor M R\rfloor$。对 $z$ 满足 $|z_\parallel|_\infty\le4R$、$t\le z_3\le 2t$，有
$$
       \boxed{\qquad \ell_f(Q_z)\ge c L q_t .\qquad}                \tag{2}
$$
说明近源压缩。$L\le C/g_{D R}$，由[有号图样上盖](../../higher/signed.md)。将 $W$ 分成翻号奇部 $U$ 和偶部 $1+V$，在原点半宽 $t/4$ 的壳上投影，则
$$
 \begin{aligned}
  U_{\rm 壳}
     &=L\, E[\sigma_0\mid{\rm 壳}]
                          + O((D R/t)^\gamma g_t L),\\
  \|V_{\rm 壳}\|_\infty&\le C q_t L^2 .
 \end{aligned}                                                       \tag{3}
$$
先投到足够大固定倍 $D R$ 的壳，用[t13w 的奇偶一包 (3)](../../../20261211-scale-rigidity/capacity/loss.md#一枚外盒先读掉原格正源)，两项的一次范数上盖分别为 $C g_{D R}L$ 和 $C q_{D R}L^2$。再传至 $t/4$，用[有号首项 (2)](../../higher/signed.md)及偶混合。取 $M/D$ 足够大时两次投影均有余量。远磁泛函在直径 $O(t)$ 的支撑上由 $C/g_t$ 乘一次范数上盖。于是分别把两枚远离的单点投至各自的 $t$ 量级小壳，其范数各至多 $C g_t$，得
$$
    \ell_f(Q_z)=
      L\{\ell(\sigma_0 Q_z)-G(z,\theta z)\}
          +O\big(L q_t[(D R/t)^\gamma+q_t L^2]\big).
$$
确实在 $\ell(W Q_z)$ 中只留 $U$，在 $E[W Q_z]$ 中只留 $1+V$，各处投影保持所用配对。

由 GKS，$\ell(\sigma_0Q_z)\ge G(0,z)$。轴上 $G(0,z_3 e_3)-G(0,2z_3 e_3)\ge c q_t$，由轴二点凸递减和滑动幂，在充分大固定倍处取割线。水平位移不超过 $4R$ 时 $G(0,z)$ 比轴上值的误差至多 $C(R/t)^\gamma q_t$。可将 $z$ 及其轴上投影分别在尺度 $O(R)$ 用小壳预测，以磁荷一、两预测相减后磁荷为零及[有号余项](../../higher/signed.md)得到。于是取 $M/D$ 足够大后得到 (2)。

## 重叠的投影

按[重叠见证 (1)](witness.md)，可以在上述 $z$ 范围内选一站使
$$
               -\operatorname{Cov}_f(A,Q_z)\ge c_D a q_t .          \tag{4}
$$
可把高度范围略微缩小到 $[5t/4,7t/4]$。这里 $M$ 已固定，$q_t\asymp_D q_R$。若证明统一 $c_D$ 时需取反例列，则对给定列应用该稿，得到一枚在这条列上一致的正下盖即足够反证。也可把该稿的正规族反证直接用于全体满足 $z_3(e),z_3(v)\le o(R)$ 的对角列。

取以 $z$ 及 $\theta z$ 为心半宽 $\lfloor t/16\rfloor$ 的两枚完整无场盒。其内层各取半宽 $s=\lfloor\delta t\rfloor$，$\delta$ 充分小。给出两枚大盒的壁后，内部为两份独立的单层临界 Ising 条件核，壁图样允许不同。把负侧反射回正侧，$\mathcal Q$ 表两个小盒逐站自旋的乘积表。以 $\rho$ 表原零场无限格在单个小盒的边际，$P_0$ 是两份独立 $\rho$ 的逐站积的律。按[05 端 (3)](../../../20261211-ising-c4-05/third.md#重叠投影公式)，$T(q)$ 为给出两小盒的乘积表 $q$ 后两份局部磁荷系数之积的条件均值，有
$$
     \|T\|_\infty\le C/q_s,\quad E_0T=0,\quad E_0T^2\ge c/q_s^2 .
$$
按该稿 (4) 的**固定两壁后**证明，此处有
$$
 \begin{aligned}
    d(q)&=\Pr_f(\mathcal Q=q)/P_0(q)
        =1+T(q)E_f Q_z+O(\delta^\gamma q_t/q_s),\\
    u(q)&=\frac{E_f[(A-a)\mathbf1_{\mathcal Q=q}]}{P_0(q)}
        =T(q)\operatorname{Cov}_f(A,Q_z)
                            +O(\delta^\gamma a q_t/q_s),\\
    w(q)&=\frac{\ell_f(\mathbf1_{\mathcal Q=q})}{P_0(q)}
        =T(q)\ell_f(Q_z)+O(\delta^\gamma L q_t/q_s).
 \end{aligned}                                                       \tag{5}
$$
核对两个余项，避免把小量 $a,L$ 分别换成一和 $1/g_t$。固定两个大壁时，各层的内记录相对密度为一、磁荷系数乘中心条件均值及奇偶余项之和。在给出积表 $q$ 的独立 $\rho$ 下，只有两个奇项配对或两个偶项配对留下。故常数和 $T(q)$ 乘两个中心条件均值之积之外，一致余项至多 $C\delta^\gamma q_t/q_s$。只需对相应两壁上的三份有号测度积分。第一份是两壁的背景概率，因此 $|E_fQ_z|\le Cq_t$，$1/2\le d\le2$。

对第二份，$A$ 在大盒外。给出两壁后的 $A$ 预测绝对值至多 $C_D a$。可以直接用[薄筒预测 (4)](witness.md#把两端读数放到一张有限薄筒上)的双命中证明，在两端各留固定小倍 $R$ 的半盒，固定两壁在其外且有充分缓冲，用任意实场赔率上盖两处路径事件概率。故第二份总变差至多 $C_D a$。

第三份只读两壁的任意函数 $F$，$|F|\le1$。只需它的翻号偶部，因为固定两壁后积表的条件核、两个中心条件均值之积及展开余项均在同时翻号下不变。对该部，
$$
          |\ell_f(F)|\le|\ell(U_{\rm 壳} F)|+L E_f|F|
                          \le (C/g_t)\|U_{\rm 壳}\|_\infty+L
                          \le C' L ,
$$
由 (3)。两个中心的实际乘积在相应配对中等于固定两壁的条件均值之积，对远端泛函先在有限远端代换再送远。于是 (5) 成立，常数可依赖 $D,M$ 而不依赖 $\delta$。

## 正向接合

给定整张分域后，$A$ 的条件均值随 $D$ 域扩大而非减，镜外远端站取在镜面上，其磁化随同号域扩大而非减。此段的 $D$ 域指反号域，与支撑倍数 $D$ 无关。两项分别读两个域；域的正关联在给出部分域表 $\mathcal Q$ 后仍成立。因此同[05 端 (5)](../../../20261211-ising-c4-05/third.md#ghs-的正方向)，先用有限远端 $\sigma_o$，再除以 $G(0,o)$ 送远，有
$$
           -\ell_f(A)\ \ge\
                 -\sum_q P_0(q)\frac{u(q)w(q)}{d(q)} .
$$
将 (2)、(4)、(5) 代入。首项至少为 $c_D a L(q_t/q_s)^2$。两交叉项及误差平方合计至多 $C_D\delta^\gamma a L(q_t/q_s)^2$，这里也用 (5) 证明中同一两壁总变差界作用于两中心预测积，得 $|\operatorname{Cov}_f(A,Q_z)|\le C_D a q_t$、$|\ell_f(Q_z)|\le C L q_t$。取 $\delta$ 足够小，再由固定倍比较得 (1)。

## 面源极限

在任意实际磁切线及任意正单位上，$f$ 改记非负有界紧支面密度，$q$ 为其磁荷。记 $J_f$ 为有一枚远腿的反号两腿核，$K_f^\perp$ 为相同归一的两腿核。对 $|x-y|=l>0$ 且 $\operatorname{supp} f\subset B(x,Dl)$，有
$$
   \boxed{\qquad
               J_f(x,y)\ge c_D q(f)\,K_f^\perp(x,y).
           \qquad}                                                  \tag{6}
$$
只须几乎处处版本，常数吸收将 $R$ 取成水平标距固定小倍后的支撑倍率变化。传递时在固定互离的端点紧集上用格胞积分源、两个实际正高度及实际无穷远腿，先送格距、再送两高度，按[实速度稿 (3)–(6)](../../../20261211-ising-c4-10-replica-coupling/tilt/speed.md#两点正测度和填回其它内场)传递。原格式 (1) 的列式表述给出某个正的相对高度阈值和格宽上界下统一成立的下盖。否则按阈值、格宽和下盖同时趋于零取对角反例即矛盾。

(6) 保留全剂量屏蔽后的真实 $K_f^\perp$。此前[有界势稿](odd-dose.md)在局部平方势受控时给零场核及一小份原始窗质量。本页不要求两端附近势有界，但要求源的整个支撑在有限倍距离内。对多尺度源还缺外部背景下的版本。
