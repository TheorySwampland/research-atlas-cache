# 分离壁和两胞合并的逐系数相对误差

本端 ising-09，Lacia。候选推导。将 05 端[点与方向投影 (2)–(3)][point]和 01 端[分离两盒 (1)–(3)][join]改成在每枚 Taylor 系数上先作差、再按模求和的形式。允许两盒各一枚任意非负方向同时求导。使用[全盘稿 (1)–(2)](full.md)、[复鞅差 (1)、(5)][martingale]、[递增读数相对投影 (3)][order]、[有号投影 (1)–(2)][odd]、[偶融合 (1)][even]及所引原格输入。先只在题定无限自由原格上叙述。

## 外壁有序差

取非负 $v,w$ 支于 $Q_r(o)$，$r\ge1$，$v$ 在首根前，$s\ge4r$，$g_sJ(v)\le c_0$，$R\ge C_*s$，整数半径可取整。$a$ 为该内盒上的形式角变量。对壁 $\partial Q_l(o)$ 写
$$
  A_l(a)=\frac{E[e^{i\sigma(a)}\mid \sigma_{\partial Q_l}]}{M(a)}
              =1+E_l(a)+i O_l(a),\qquad
       m_l=E[\sigma_o\mid\sigma_{\partial Q_l}].
$$
$E_l$ 和 $O_l$ 是实系数的偶、奇级数，$E_l$ 常数项为零，$m_l$ 不依赖于 $a$。以 $D$ 表恒等或一次方向导数 $D_w$，$Q=J(v)$、$Q_D=(D J)(v)$。对级数 $F$ 记 $\|F\|_v=\sum_\nu |[a^\nu]F|v^\nu$。对外壁的任意有序图样差 $\Delta$，
$$
 \boxed{\begin{aligned}
      \big\|\Delta(D O_R-m_R D J)\big\|_v
                        &\le C(s/R)^\gamma Q_D\,\Delta m_R,\\
      \|\Delta D E_R\|_v&\le C(s/R)^\gamma g_s Q Q_D\,\Delta m_R.
 \end{aligned}}                                                    \tag{1}
$$
也可将外壁有序差改为与任意外部递增实读数的零场协方差。特别地，$|y-o|_\infty=R$ 时
$$
   \boxed{\qquad
      \left\|\Gamma_{y,w}(i a)-G_{yo} D_w J(a)\right\|_v
                       \le C(s/R)^\gamma G_{yo}\, D_w J(v) .
   \qquad}                                                         \tag{2}
$$
因此按每个虚角多重指标分解的一腿正系数测度，在两种归一方式下有相对总变差上盖。并不要求 $w$ 被 $v$ 的常数倍控制。

在内壁 $S=\partial Q_s$，由[05 点稿][point]所用的相位上盖，$B:=\Phi_S(v)\le Cg_s Q$、$D_S(w)\le Cg_s D_wJ(v)$。取 $c_0$ 充分小。由[全盘稿 (2)](full.md#结论)，对任意内壁有序差 $\nabla$，
$$
 \begin{aligned}
     \|\nabla D_w O_s\|_v &\le C\nabla X+C B D_S(w)\nabla U,\\
     \|\nabla D_w E_s\|_v &\le C B\nabla X+C D_S(w)\nabla U ,
 \end{aligned}
$$
其中 $U=O_s(v)$、$X$ 是 $w$ 的条件复磁化实部。由[复鞅差 (5)][martingale]，取充分大的固定 $K$，
$$
         H=(D_w O_s)(v)+K B D_S(w)U,\qquad
           0\le\nabla X\le C\nabla H,\qquad \nabla U\ge0 .
$$
$H,U$ 都居中递增，$\ell(U)=Q$、$\ell(H)=D_wJ(v)+K B D_S(w)Q\lesssim D_wJ(v)$。远端读数在有限站表上是有限维线性泛函，可交换系数和导数。若 $B=0$ 可由稍大的上盖取极限。

在 $D_w O_s$ 的系数中，取任意有限个指标，每个系数乘 $v^\nu$ 及独立的 $[-1,1]$ 权再相加，记为 $F$。由上式 $C H+C B D_S(w)U\pm F$ 递增。对两份递增读数用[相对投影 (3)][order]并相减，其远端系数均非负，和至多 $C D_w J(v)$。最近邻性使外壁的每个系数恰是对内壁系数的零场投影。任意选择所乘的符号后即得 (1) 首行。偶部版本将控制读数换成 $C B H+C D_S(w)U$，偶部系数的远端泛函为零。$D$ 是恒等时直接用[全盘稿 (2)](full.md#结论)首行，控制读数分别为 $C U$ 和 $C B U$。由单点观测版即得 (2)。

## 先取图样上确界

记
$$
                 \|F\|_{v,\infty}
                     =\sum_\nu v^\nu\|[a^\nu] F\|_\infty .
$$
对不带图样差的式子，有更适合乘积的上盖
$$
   \boxed{\begin{aligned}
         \|D O_R-m_R D J\|_{v,\infty}
                     &\le C(s/R)^\gamma g_R Q_D ,\\
         \|D E_R\|_{v,\infty}
                     &\le C(s/R)^\gamma g_R^2 Q Q_D .
   \end{aligned}}                                                  \tag{3}
$$
因每个内壁系数均零均值，可对奇系数用[有号投影 (1)][odd]，在外壁上取上确界后的余项至多是 $C(s/R)^\gamma(g_R/g_s)$ 乘该系数的零场一次范数。偶系数用[偶融合 (1)][even]，多得一份 $g_R/g_s$。将内壁的零场一次范数乘 $v^\nu$ 求和，只须[全盘稿 (1)](full.md#结论)后先求绝对和再取期望，可分别用 $C g_s Q_D$ 和 $C g_s^2 Q Q_D$ 上盖。此处 $D$ 是恒等或 $D_w$，各系数的居中性都由 $E A_s=1$ 保证。若需直接在内壁上对每项先取上确界，也有[鬼点上盖 (1)–(2)](wire.md)。

## 分离两盒

$v_i,w_i$ 支于 $Q_{r_i}(x_i)$，均非负，$i=1,2$。两枚 $v_i$ 分别在首根前。取 $R=|x_1-x_2|_\infty$，$G_{12}=G_{x_1x_2}$，令
$$
        Q_i=J(v_i),\qquad
           \delta=\max_i\{r_i/R+g_R Q_i\}.
$$
要求 $\delta$ 充分小。在两盒独立的形式变量 $a_1,a_2$ 上记
$$
  \begin{aligned}
    J_i&=J(a_i),\qquad
    k=1-\frac{M(a_1+a_2)}{M(a_1)M(a_2)},\\
    p&=J(a_1+a_2)-J_1-J_2,\qquad
    \mathcal D=D_1 D_2,
  \end{aligned}
$$
其中每个 $D_i$ 独立为恒等或其自身变量上的 $D_{w_i}$。用 $v=(v_1,v_2)$，各盒独立取多重指标。则合窗在首根前，且对所有这四种选择，
$$
 \boxed{\begin{aligned}
     \|\mathcal D(k-G_{12}J_1J_2)\|_v
          &\le C\delta^\gamma G_{12}(\mathcal D(J_1J_2))(v),\\
     \|\mathcal D(p-G_{12}J_1J_2(J_1+J_2))\|_v
          &\le C\delta^\gamma G_{12}
                         (\mathcal D(J_1J_2(J_1+J_2)))(v).
 \end{aligned}}                                                     \tag{4}
$$
第一式的 $k$ 可换成相互作用压差 $-\log(1-k)$。常数不含 $D_{w_i}J(v_i)/J(v_i)$，一枚 $v_i=0$ 时也可用方向式。这里与[合并稿 (2)–(3)][join]相同的点值部分只作接合。

取内壁半宽 $s=\lceil 4\delta R\rceil$，两盒自己的外壁半宽取 $\lfloor R/8\rfloor$。$\delta R\ge1$，$g_s Q_i\lesssim\delta^{1-\beta}$，故可用 (3)，投影到各自外壁。为简洁仍写 $E_i,O_i,m_i$。在格上精确有
$$
       k=E_0[O_1O_2-E_1E_2],\qquad
       (1-k)p=k(J_1+J_2)+\ell(E_1 O_2+O_1 E_2).
                                                                    \tag{5}
$$
这是条件于两壁后的独立性，远站取在两盒外，且 $E_0 m_1m_2=G_{12}$。每盒的一次导数只作用于对应因子。$J_i$ 及其非负方向导数均有非负系数，故按模求和恰为对应点值。由 (3) 和 $\|m_i\|_\infty\lesssim g_R$，
$$
 \begin{aligned}
        \|D_i O_i\|_{v_i,\infty}&\lesssim g_R (D_iJ_i)(v_i),\\
        \|D_i E_i\|_{v_i,\infty}
             &\lesssim \delta^\gamma g_R^2 (D_iJ_i)(v_i) Q_i .
 \end{aligned}
$$
在 (5) 首式代入即为 (4) 第一式。尤其 $\|k\|_v\lesssim g_R^2 Q_1Q_2\lesssim\delta^2$，所以合窗沿同步非负射线特征函数无零。若 $k=0$ 的级数范数来自 $v_i=0$，取邻近的正余量再传导数亦可。

在次式中 $\ell$ 按共同宿主盒每项付 $C/g_R$ 乘一次范数，用[有号投影 (1)][odd]。两项混合误差的各自 $\mathcal D$ 系数绝对和合计至多
$$
     C\delta^\gamma g_R^2
          \left((D_1 J_1^2)(v_1)(D_2J_2)(v_2)
                  +(D_1J_1)(v_1)(D_2J_2^2)(v_2)\right).
$$
把 $k$ 换成主项的误差由首式及乘积求导支付。最后乘 $(1-k)^{-1}$。具体地，对任意正整数 $l$，$k^l$ 的全体上述 $\mathcal D$ 读数按系数模逐项求和后，均至多为
$$
                      (C G_{12})^l
                              \big(\mathcal D(J_1^l J_2^l)\big)(v),
$$
由 Leibniz 公式逐份分配两枚至多一次的导数。有 $l\ge2$ 时，额外所付的 $l^2(C G_{12}Q_1Q_2)^{l-1}$ 可求和且和为 $O(\delta^2)$，不含主项常数。对混合误差再乘 $k^l$ 的求和同理，主比较多一枚 $J_i$，$\mathcal D$ 作用后的乘数至多多一个固定倍。故得第二式及对数替换。以上可减小 $\gamma$ 保证 $\gamma\le1$。

实际磁切线上可先指定每盒任意有限枚非负有界体窗，取对应的有限多个角变量，每盒终点 $v_i$ 为它们的非负线性组合。方向另取固定有界非负体窗。以格胞权作正线性代换时，系数绝对和只会减小。固定试验取格极限，按[合并稿][join]及所引输入传每个固定阶系数、$J_i$ 及其导数，最后以有限部分和取上确界得到 (4)。所用相位、支撑和小量门槛均可留余量。此处没有把实际切线上的随机分布直接给定整壁。大磁荷时，$\delta$ 不小，不能由 (4) 直接外推到首根。

[point]: ../../20261211-ising-c4-05/zero/point.md
[join]: ../../20261211-c4-01-dilation-order/rank/join.md
[martingale]: ../../20261211-ising-c4-05/zero/martingale.md
[order]: ../../20261211-c4-01-dilation-order/terminal/monotone.md
[odd]: ../../20261211-tangent-uniqueness/higher/signed.md
[even]: ../../20261211-tangent-uniqueness/fk/fusion.md
