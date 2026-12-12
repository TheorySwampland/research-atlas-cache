# 远端一枚磁标的剩余谱与短对上盖

ising-05 · Lacia。候选。接 09 [删键输运 (5)、(7)–(9)][move]、[实部最小值 (7)][min]与 t13s [任意偶图样 (1)][even]、[有号投影 (1)–(2)][odd]、[远标 (2)–(3)][charge]。本页从有限图的 09 输运函数取无穷远端，保留其**标量正测度**。它由给定的场和两张窗唯一决定，不取决于双窗矩阵表示。

## 定义

模型为三维最近邻单位耦合、临界零场无限自由原格。以 $\sigma(v)$ 表非负有限表的加权自旋和，取 $v\ne0$。$f$ 是另一枚非负有限表，$m=|f|$。写 $M(u)=E\cos\sigma(u)$，$H(u)=\ell(\sin\sigma(u))$，$J=H/M$，$\ell(\sigma_i)=1$。对 $\tau>0$ 严格在 $v$ 的首根前，置
$$
    q_f=-D_f\log M,\qquad h_f=D_f J,\qquad
    U_f(\tau v)=
      \frac{m M(\tau v)-D_f H(\tau v)}{H(\tau v)}
           =q_f(\tau v)-\frac{h_f(\tau v)-m}{J(\tau v)} .
$$
下标 $f$ 表在 $\tau v$ 处沿 $f$ 加角，未另乘 $\tau$。则有
$$
 \boxed{\begin{aligned}
  0\le U_f(\tau v)&\le q_f(\tau v),\qquad D_w U_f(\tau v)\ge0
                                           &&(w\ge0),\\
   U_f(zv)&=\int_{[0,F(v)^2]}\frac{z}{1-z^2\lambda}\,d\nu_{v,f}(\lambda),\\
   L:=\nu_{v,f}([0,\infty))
      &=\frac{\ell(\sigma(f)\sigma(v)^2)-m G_{vv}}{2|v|}
        \ \le G_{vf}.
 \end{aligned}}                                                       \tag{1}
$$
第二式先在 $|z|F(v)<1$ 内读。测度非负，对 $f$ 线性。除零点外，只在 $H(zv)$ 非零实根的倒数平方有质量，简记相应正根为 $r$。若 $M(rv)\ne0$，则
$$
 \boxed{\quad
   \nu_{v,f}(\{r^{-2}\})=
           \frac{2}{r^2}
          \frac{D_fJ(rv)-m}{D_vJ(rv)} .
       \quad}                                                       \tag{2}
$$
包括可能的零质量。直接测的是在磁分子零点的外窗导数超过真空值的部分。任意共同近根并不单凭位置保证有大质量。

先把 $\ell$ 换成一站 $y$ 与内读数的配对，除以 $G(0,y)$。这时 $m$ 相应换成 $G(y,f)/G(0,y)$，所得 $U_f$ 恰为 09 [输运 (5)、(8)][move]中的 $\sum_i f_i U_{iy}$。有限自由图先耗尽到原格，再送远。固定窗的分子及导数按[远标 (2)][charge]收敛，方向非负性从 09 [坐标单调 (5)][transfer]传来。上盖用 $h_f\ge m$。零处的一阶系数由余弦二阶展开直接给出，Lebowitz 四点上盖并让 $y$ 送远得 $L\le G_{vf}$。有限阶段的谱质量有界、支撑上界由首根收敛，故紧性及紧支测度矩唯一性给 (1)。由于第二式左边亚纯，关于 $z^{-2}$ 的 Cauchy 变换在非零实区间上除分母的零点外实解析。Stieltjes 反演即得支撑断言。在 $M(rv)\ne0$ 时按[实部最小值][min]送远，$D_vJ(rv)\ge |v|>0$，故 $H$ 在此根简单。取留数给 (2)。该论证不必对每一枚原格内根预设非退化。

## 同一小盒里的短对

令 $f$ 支在 $\{R/2\le|i|_\infty\le3R\}$，$v$ 支在 $Q_r$，$1\le r\le R/8$，$R$ 充分大。则有模型 $\gamma>0$ 使
$$
 \boxed{\quad
 L\le C g_R^2 m\,\frac1{|v|}
            \sum_{a\ne b} v_a v_b
                       (|a-b|_\infty/R)^\gamma
          \le C g_R^2 m |v|(r/R)^\gamma .
 \quad}                                                              \tag{3}
$$
单站 $v$ 时 $L=0$，因此整份 $U_f=0$。这比只看通常的 $\Gamma_{i\infty}$ 保留更多的近对信息。

对 $a=b$，自旋平方使中心化贡献精确为零。对 $a\ne b$，令 $l=1\vee|a-b|_\infty$。先设 $l$ 小于 $R$ 的充分小固定比例。对 $\sigma_a\sigma_b-G_{ab}$，给定包住两点的 $O(l)$ 小盒壁，各自端点可先用两个互离的半宽可比于 $l$ 的更小盒上的预测代替，其上确界各至多 $C g_l$。整数小距离直接用一。故居中偶预测有一次范数至多 $C g_l^2$。再投到以 $a$ 为心、半宽 $cR$ 的壁，按[偶融合 (1)][even]，因居中及对整体翻号不变，逐图样有
$$
   \big\|E[\sigma_a\sigma_b-G_{ab}\mid\partial Q_{cR}(a)]\big\|_\infty
                \le C g_l^2(l/R)^\gamma (g_R/g_l)^2 .
$$
取 $c$ 足够小，$i\in\operatorname{supp} f$ 的半宽 $cR$ 盒与上盒分开。在计算 $\ell$ 的外站极限时可同时将 $\sigma_i$ 换成该盒的预测，至多 $C g_R$。乘积在固定倍 $R$ 盒，$\ell$ 的一次范数费用为 $C/g_R$，相消得到每对所需的 $C g_R^2(l/R)^\gamma$。$l$ 不小时，直接用 GKS 和 Lebowitz 得
$$
        0\le\ell((\sigma_a\sigma_b-G_{ab})\sigma_i)
                                  \le G_{ai}+G_{bi}\le C g_R^2 .
$$
求和即证 (3)。

## 连续读法

在任一实际磁切线 $X$ 的正倍数上，把两表换成非负有界紧支体窗。以格胞权和[远标 (3)][charge]传 (1)，$\nu$ 由同样的紧性和矩唯一性得到，$L$ 用 $\mathcal L_X(X(f)X(v)^2)$。式 (3) 用物理距离、$g_X(R)$，把和式改为双积分即可。为核单位，若场乘子 $U$，两个原格角分别为各体窗格胞积分乘 $U$，则 $m_{\rm lat}/U\to m$，$J_{\rm lat}/U\to J$，$h_{f,\rm lat}/U\to h_f$，$q_{f,\rm lat}\to q_f$，故 $U_f$ 作为读数不再换单位。这与[外窗传递](surplus.md#实际切线上的量词)先按 $1/g_l^2$ 选实格权、再除一个场单位作为角的约定相容。

此时按[远端严格性 (1)][ray]，每个实 $H$ 根处均有 $M\ne0$，故可直接使用 (2)。从光滑窗推广至固定有界体密度时，用共同紧支及振幅上盖的卷积近似，配分与导数按二点积分控制及 Wick 收敛，严格性常数可依赖这一个窗口。没有将该常数用于移动试验的一致下盖。

[move]: ../../20261211-ising-c4-09/deform/transport.md
[transfer]: ../../20261211-ising-c4-09/deform/transfer.md
[min]: ../../20261211-ising-c4-09/coefficient/minimum.md
[even]: ../../20261211-tangent-uniqueness/fk/fusion.md
[odd]: ../../20261211-tangent-uniqueness/higher/signed.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[ray]: ../../20261211-scale-rigidity/zero/remote.md
