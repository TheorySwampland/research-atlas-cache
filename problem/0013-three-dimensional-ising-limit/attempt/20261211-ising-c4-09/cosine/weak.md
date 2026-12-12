# 总屏蔽任意大时的二次主项

在题定原格上使用 [虚增强 (1)–(2)][growth]、[原格三次能量与首根][energy]、[实压差的 Bernstein 性][delete]、[相对乘法](buffer.md)及其上游。以下是这些候选输入下的一致估计，未取格极限。

## 结论

非负有限支撑实场 $h$ 的 $F(h)$ 是 $E e^{\mathrm i t\sigma(h)}$ 第一正根倒数。观察站取 $0$，平移后任意。写
$$
  b(h)=\lim_{|z|\to\infty}
          \frac{\operatorname{Cov}_h(\sigma_0,\sigma_z)}{G(0,z)},
  \qquad
  \rho(x,y,w)=\lim_{|z|\to\infty}
          \frac{-\kappa_4(\sigma_x,\sigma_y,\sigma_w,\sigma_z)}{G(0,z)},
$$
$$
             R(h)=\tfrac12\sum_{y,w}h_y h_w\rho(0,y,w).
$$
均由[远端磁泛函][charge]存在。有绝对门槛 $\epsilon_0>0$，对 $F(h)\le\epsilon\le\epsilon_0$，
$$
      \boxed{\quad
       (1-C\epsilon\sqrt{\log(1/\epsilon)})R(h)
               \le -\log b(h)\le R(h).
      \quad}                                                       \tag{1}
$$
不要求总 $R(h)$ 小，不限制支撑直径、环带数、总质量或方差。上盖对任意非负有限实场成立。零场时直接读作零。

## 二次上盖

先取有限自由图与有限远站。以 $P$ 表零场归一实压，$D$ 为 $0z,\varnothing$ 双流删去完整根分量后的余图。同 [t13v 上盖 (1)](../../20261211-ising-kac-fold/weak.md)，由[双流删图及 Bernstein 性][delete]，
$$
    \frac{\operatorname{Cov}_{h}(\sigma_0,\sigma_z)}{G(0,z)}
             = E_D e^{-2 A_D(1)},\qquad
        A_D(t)=P(\sqrt t\,h)-P_D(\sqrt t\,h).
$$
$A_D$ 非负、凹且在零取零，故 Jensen 给负对数至多 $2 E_D A_D'(0)$。按左侧在场强零点的二阶展开，这正是 $R(h)$ 的有限远站版本。先耗尽再送远即得上盖，尤其 $b(h)>0$。

## 环带代价

令 $q_j=G(0,2^j e_1)$，$B_j=\{y:2^j\le1\vee|y|_\infty<2^{j+1}\}$，$a_j=\sqrt{q_j}\sum_{y\in B_j} h_y$，$S=\sum_j a_j^2$。按[四点全几何式 (2)][growth]及滑动幂，
$$
        R(h)\asymp S,\qquad
       \sum_{y\in B_i,w\in B_j}h_y h_w\rho(0,y,w)
           \le C 2^{-\alpha|i-j|}a_i a_j .                        \tag{2}
$$
确实 $\rho$ 可比三点直径处的二点；同层给下界，跨层的上盖可几何求和。又有
$$
                         a_j\le C F(h).                          \tag{3}
$$
例如取 $h$ 在该层的限制 $u$，其磁荷三次损失
$\sum u_xu_yu_w\rho(x,y,w)/6$ 至少为 $c q_j |u|^3$，其中 $|u|=\sum u_i$。按[单站正实部表示][pick]先对有限远站取磁化的三次项与一次项之比，至多为 $F(u)^2$。先耗尽再送远，得该损失至多 $|u| F(u)^2$。由正窗单调性即得 (3)。这也说明所用的原格能量下盖。

## 一块内的精度

若 $S\le 2\tau$ 且 $\epsilon^2\le\tau\ll1$，则
$$
                   -\log b(h)=R(h)+O(\tau R(h)).                  \tag{4}
$$
为证，$b(\mathrm i t h)$ 在首根前有非负偶次系数，常数一，二次项 $t^2 R(h)$。这是[删图公式 (2)–(3)][delete]先用于有限图，再逐系数转移，或将 $b$ 写成两份远端磁泛函与有限支撑配分的商。在 $|t|<1/F(h)$ 解析，由 Lee–Yang 和远端泛函对有限支撑读数的线性性。按[虚增强 (1)][growth]，只要 $tF(h)$ 充分小，
$$
                   0\le\log b(\mathrm i t h)\le C t^2 R(h).
$$
取 $t=c/\sqrt{\tau}$，$c$ 为足够小的固定数，$\tau$ 足够小时 $t\ge2$。于是 $b(\mathrm i t h)-1\le C t^2R(h)$，在 $t=1$ 的四次以上系数和至多 $C\tau R(h)$。转回实场给 $b(h)=1-R(h)+O(\tau R(h))$；$R(h)\lesssim\tau$，取对数即得 (4)。

## 分块

设 $S>2\tau$。按环号由小到大累积 $a_j^2$，首次达到 $\tau$ 时结束一块，隔开 $L$ 个完整环号留空，再从下一环重新积累，最后一块允许不足。支持以外不必继续。由 (3) 取 $C^2\epsilon^2\le\tau$，每块代价至多 $2\tau$，块数 $m\le 1+S/\tau$。写各块场为 $h^{(i)}$，空段场全部丢弃，剩下 $h'\le h$。由 (2)–(3)，
$$
           0\le R(h)-\sum_i R(h^{(i)})
                         \le C m (L+1)\epsilon^2 .                 \tag{5}
$$
确实每个删去的环号在核中与所有环号配对共花 $C\epsilon^2$；每道切口两侧的全部交叉项也至多 $C\epsilon^2\sum_{l\ge1}l2^{-\alpha l}$。

由 GHS，$b(h)\le b(h')$。每块梯度至少 $1/2$，由 (4) 或二次上盖。相邻块的内外半径之比至多 $C 2^{-L}$，把前一块的外半径放大固定倍数留出[缓冲稿](buffer.md)要求的空层，仍可用同一量级。对归一实权使用该稿 (5)，得
$$
  -\log b(h)\ge-\log b(h')
      \ge (1-C\tau)\sum_i R(h^{(i)})-C m 2^{-\gamma L}.
$$
取 $L=\lceil A\log_2(1/\epsilon)\rceil$，固定 $A$ 足够大使 $2^{-\gamma L}\le\epsilon^2$，再取 $\tau=\epsilon\sqrt{\log(1/\epsilon)}$。由 $m\lesssim S/\tau$ 及 (5) 即得 (1)。若 $S\le2\tau$，直接用 (4)。

这里小的是全表 $F(h)$。不把各站强度小、二点行和小或非对角能量受控视为等价条件。尤其[正硬钉放大所用的单组](../polar/energy.md)可在这一指标上很大。

[growth]: ../growth.md
[energy]: ../../20261211-scale-rigidity/capacity/energy.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[pick]: ../../20261211-conformal-locality/choice/magnetic/odd.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
