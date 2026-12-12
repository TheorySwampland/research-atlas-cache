# 全阶极点的一次光向导数

采用[相反调制 (1)–(5)](beat.md)、[倾楔 (1)–(4)](tilted.md)、t16x [无消矩的两岸差 (1)](../../20261211-ising-kac-fold/mirror/gap.md)及[类空配对 (4)](spacelike.md#真空配对)和所列候选输入。对每条实际切线统一。以下把 $R$ 写成 $q$，取 $K=q\ge2$。固定一枚实光滑紧支时空窗 $f$ 及有限个光滑紧支时空磁窗的有序积 $D$，每枚磁窗和 $f$ 严格类空。允许 $D$ 非自伴。内积第二槽线性。令
$$
  \begin{gathered}
    A_q^{\rm c}=\mu(\cos qx),\quad A_q^{\rm s}=\mu(\sin qx),\qquad
    V_q(z)=J[(m^2/q^2+z)^{-1}],\quad \Re z>0,\\
    w_q^\sigma(z)=ib\widehat f(a,b,k)A_q^\sigma V_q(z),\qquad
    F_q^\sigma(z)=
       \langle D^*\Omega,w_q^\sigma(z)\rangle
              -\langle w_q^\sigma(\bar z),D\Omega\rangle ,
                     \qquad \sigma\in\{{\rm c},{\rm s}\}.
  \end{gathered}
$$
这里 $x$ 是内部位置，$m$ 是输入磁质量，$V_q(z)$ 不含算子边值。$\sigma$ 在本页不表示楔的一侧。

## 一致于阶数的幂

对每个 $0<\nu<1/20$ 有 $a_0=a_0(\nu)>0$ 使
$$
   \boxed{\qquad
        \sup_{|z-1|\le a_0}|F_q^\sigma(z)|\le C_{\nu,f,D} q^{-\nu}.
   \qquad}                                                         \tag{1}
$$
亦可把圆心换成任一固定 $d>1$，局部一致。令
$$
          W_{q,j}^\sigma=ib\widehat f A_q^\sigma
                             J[(1+m^2/q^2)^{-j}],\qquad j\ge1 .
$$
则
$$
   \boxed{\quad
      |\langle D^*\Omega,W_{q,j}^\sigma\rangle
                      -\langle W_{q,j}^\sigma,D\Omega\rangle|
        \le C_{\nu,f,D} a_0^{1-j}q^{-\nu}.
   \quad}                                                          \tag{2}
$$
给定实窗 $f$，这里不对 $\widehat f$ 取实部，正弦支也不多乘 $i$。可按实数线性叠加。式 (1) 为复参数真空配对，未声称在非实 $z$ 存在对应的 Hermitian 局域算子。证明只在实轴上使用有侧算子，然后对**标量配对**作延拓。

## 分布估计

在 $\Re z>0$ 内任一固定紧集，$F_q^\sigma$ 全纯，且连同任意预先固定阶的导数均有
$$
                    |F_q^\sigma(z)|\le C q^{\delta_+},
                     \qquad 0<\delta_+=\beta-1/2<1/4 .              \tag{3}
$$
确实 $\|V_q(z)\|\le C m_X(q)$，$m_X(q)^2=K_X(1/q)/q$，剖面收缩，余下用[全角稿 (4) 上方](angle.md#撤去一次导数)的外变量测度上盖。固定词与伴随词的真空范数由磁能量图控制。导数用稍大紧集和 Cauchy 公式。

先取 $\nu<\nu_1<\nu_2<1/20$。若 $\chi$ 为实光滑函数，支在固定紧区间 $I\Subset(1,\infty)$，则某有限 $l$ 有
$$
       \left|\int\chi(d) F_q^\sigma(d)\,dd\right|
                    \le C_I \|\chi\|_{C^l} q^{-\nu_2}.               \tag{4}
$$
取相反调制稿两枚 $B_{q,\pm q}$ 的半和及半差除以 $i$。后一份是 Hermitian 型，因为换频即取伴随。倾楔稿的卷积、光向矩形及零旋转估计对两份单频分别成立，局域性也分别成立。对两岸差直接用 t16x 该稿 (1) 的单频式。故类空稿 (4) 适用于半和与半差除以 $i$，主内部因子分别为
$$
         (1-A_q^{\rm c})\int\chi(d)V_q(d)\,dd,\qquad
             -A_q^{\rm s}\int\chi(d)V_q(d)\,dd .
$$
前一份中的恒等项可换成 $\int\chi(d)d^{-1}dd$ 乘 $J1$，在时空测试后误差至多 $C q^{-2}\|\chi\|_1$。这是 $(d+m^2/q^2)^{-1}-d^{-1}=O_I(m^2/q^2)$ 和 $\widehat f$ 的迅降。替换后是实局域磁导数，其配对差为零。真空识别误差 $O(q^{\delta_+-1})$ 亦更小。各步骤在固定 $I$ 上只用了 $\chi$ 的有限阶半范数。也可在固定支撑的光滑函数空间对 $q^{\nu_2}\int\chi F_q^\sigma$ 用一致有界原理，因为每份 $\chi$ 的上盖对切线和 $q$ 都一致。证 (4)。

固定 $I'\Subset\operatorname{int}I$。以宽 $q^{-\kappa}$、积分一、消去前 $N$ 阶正次矩的实光滑窗逼近每个 $d\in I'$。由 (4)、(3)，
$$
        \sup_{I'} |F_q^\sigma|
           \le C_{I,N}\big(q^{-\nu_2+(l+1)\kappa}
                         +q^{\delta_+-(N+1)\kappa}\big)
           \le C_{I'} q^{-\nu_1} .                                  \tag{5}
$$
先取足够小的固定 $\kappa>0$，再取足够大固定 $N$。无需令常数在 $I$ 贴近一时一致。

## 到达等虚度

令 $0<a<1/16$，取 $I'=[1+a,1+2a]$。在这段上以含两端点的 $n+1$ 个等距结点作 Lagrange 插值。对 $|z-1|\le a$，基多项式绝对值之和至多
$$
              \sum_{j=0}^n\frac{(3n)^n}{j!(n-j)!}\le(6e)^n .
$$
余项用 $|\zeta-1|=1/2$ 上的 Cauchy 公式，每个结点给的比值至多 $3a/(1/2-2a)\le8a$。由 (3)、(5) 得
$$
         |F_q^\sigma(z)|\le C_a(6e)^n q^{-\nu_1}
                        + C(8a)^{n+1}q^{\delta_+}.
$$
取 $n=\max(1,\lfloor c\log q\rfloor)$，先选 $c>0$ 使 $c\log(6e)<\nu_1-\nu$，后选 $a=a_0$ 使 $c\log(1/(8a))>\delta_++\nu$。$I,I'$ 及 (5) 所需的逼近阶数均可在选定 $a$ 后再定。这证明 (1)，移到其它固定正实圆心 $d>1$ 用同一构造。取 $z=1$ 的 Taylor 系数，实号 $(-1)^{j-1}$ 两槽一致，即为 (2)。

## 可传递的极限

若在切线列上把 (2) 的波减去任意实数倍 $ib\widehat f J1$，再除以 $r_q>0$，$a_0^{1-j}q^{-\nu}=o(r_q)$，则所有固定磁词的配对差仍趋零。若该列有共同质量多项式上盖，且时空测试后在极限切线上有弱极限，则 08 [局域记录](../../20261211-ising-c4-08-even-spectrum/screen/record.md#接入类空近似)中由磁词进入真实圆盘的步骤适用。此处删去的实数可以依赖 $q$，与测试 $f$ 无关。式 (2) 没有自行提供低能强紧性或证明极点系数的等式。
