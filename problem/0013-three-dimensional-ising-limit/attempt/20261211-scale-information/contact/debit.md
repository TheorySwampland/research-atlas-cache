# 同窗三次严格差给出一段树上总荷差的单向增量

Lacia，ising-max-04（t180）。候选。接[整格三次极限 (1)–(5)](tile.md)，核用 01 [三点核 (3)](../../20261211-c4-01-dilation-order/rank/cubic.md)（1c0d5cd5）。树的几何参考 01 [随机切分 (1)](../../20261211-c4-01-dilation-order/terminal/cut.md)（be4ad611）。这里把可能在子格内接近首根的输入全部留在子格荷中，不在原窗上假设任何方差或根隙。

## 分段的不等式

沿用整格极限 (1)、(3) 的列和单位。假设每对共同移长后以 $g$ 同除的极限场对 $(Z_*,W_*)$，非负光滑紧支体窗 $h$ 同时满足
$$
        T_{Z_*}(h)\le(1-\kappa)T_{W_*}(h),\qquad
                  T_U(h)=[t^3]J_U(t h),\quad \kappa>0 .             \tag{1}
$$
只用同窗。例如[严格差 (1)–(2)](strict.md)（5c742ff1）所许的共同短距族。对整格长方体 $C$ 置
$$
       B_C=g_{r_C}^2 q(C)^3,\qquad
       \Delta_C=q_W(C)-q_Z(C),\qquad r_C=\text{最长边}.
$$
$P$ 为顶盒，根深度零，$\mathcal L_j$ 为第 $j$ 层，$B_j=\sum_{C\in\mathcal L_j}B_C$。每刀取最长边的中间三分之一内的点，取整到最近格面。以下用固定 $k$ 层，$l/r_P\to0$ 时每刀两边均占父边长的 $1/4$ 至 $3/4$，长宽比保持至多四。三代后最长边至多为原来的 $3/4$。

取 $\beta<a<1$。每一刀的实位置在中间三分之一先均匀，限制到取整后满足
$$
     \int_C \left(\frac{r_C}{d(x,\text{切面})}\right)^a
                            \,d(\mu_{Z,C}+\mu_{W,C})(x)
                         \le C_0 q(C) .                            \tag{2}
$$
空盒不限制。由整格极限 (5) 前的逐格胞积分上盖，$C_0$ 可共选使每次条件下至少一半位置可用。给定上一切分后，以下每刀均按此规则取样。

存在 $c,C>0$ 与 $0<\theta<1$，**与层数无关**，使任一固定 $k\ge1$ 及 $\epsilon>0$，下面的式子成立的概率趋一，
$$
     \boxed{\quad
      \Delta_P-\sum_{D\in\mathcal L_k}\Delta_D
             \ge c\sum_{j<k} B_j
                    -C\sum_{j=0}^k\theta^{k-j} B_j-\epsilon B_P .
     \quad}                                                         \tag{3}
$$
无需将 $o(1)$ 改成与 $k$ 一致。末项在后面只按 $B_P$ 付，不按 $q(P)$ 付。

## 固定树的极限荷

在整格极限稿的坐标中，极限读数记 $\nu=\nu_W,\ \nu'=\nu_Z$，有 $\nu'\le\nu$。$p=p_{W_*},\ p'=p_{Z_*}$，$G(t)=g_{W_*}(t)^2$。对所有固定深度的分块，
$$
 \begin{aligned}
   \frac{B_A}{B_P}&\longrightarrow
             G(r_A)\,[\nu(A)+\nu'(A)]^3 =: b_A ,\\
   \frac{\Delta_P-\sum_{D\in\mathcal L_k}\Delta_D}{B_P}
        &\longrightarrow
         \int_{\rm 跨叶} p\,d\nu^{\otimes3}
              -\int_{\rm 跨叶}p'\,d(\nu')^{\otimes3}
                     \ \ge\ \int_{\rm 跨叶}(p-p')\,d\nu^{\otimes3}.
 \end{aligned}                                                      \tag{4}
$$
右边 $r_A$ 用 $r_P=1$ 的极限坐标，$\rm 跨叶$ 要求三枚不全在同一叶。每个子胞 $\mu_{U,A}$ 的极限也是原测度的限制，故 (2) 对接受切面的子列按截断后取极限给
$$
         \nu\{x\in A:\ d(x,\text{切面})\le t\}
                           \le C (t/r_A)^a \nu(A).                \tag{5}
$$
用到了 $\nu'\le\nu$。对固定树的实位置，在有无穷多行接受这组位置时只沿那些行读 (4)–(5)。零边界指树的内切面；顶盒外壁不加假定。

## 抹开每枚叶内的点，保留所有跨叶费用

每枚 $x$ 在其叶 $D$ 中，改用中心 $x$、半径 $\lambda r_D$ 的光滑体概率核，$\lambda>0$ 是充分小的固定数，不要求抹开后仍在叶内。所得全表记 $\bar\nu$。三点独立抹开，叶标签不变。写 $p^\lambda,(p')^\lambda$ 为平均后的核，$s$ 为原三点直径，$b=\lambda\max_i r_{D_i}$。单独对最大那份积分，二点核局部可积给
$$
            p^\lambda+(p')^\lambda\le C G(\max(s,b)).
$$
当 $s\ge A_0 b$，两个核各自改变量至多 $\eta G(s)$，取 $A_0=A_0(\eta)$ 足够大。确实固定直径为一后归一核远离重合处共连续，最近对趋零时按三点核 (3) 连续延到二重点；允许场对再换长和取极限。

对跨叶三点按第一次被分开的节点 $A$ 计费。若 $A$ 在第 $j$ 层，则 $b\le C\lambda \theta_0^{k-j} r_A$，$\theta_0<1$ 只读树几何。三点到这刀的距离均不大于 $s$。因此由 (5) 和 $G$ 的滑动幂，在该节点上
$$
     \int_{\substack{\text{首次分开于 }A\\s\le t r_A}}
              G(s)\,d\nu^{\otimes3}
              \le C t^{3a-2\beta} G(r_A)\nu(A)^3
                               \qquad(0<t\le1).                    \tag{6}
$$
把直径按二幂分层即可。全节点也至多 $C b_A$。取 $\lambda$ 使 $C A_0\lambda\le1$，则将 (4) 末式两核换成平均后的核，总误差至多
$$
          C\eta\sum_{j<k}\sum_{A\in\mathcal L_j} b_A
           + C\sum_{j<k}\theta^{k-j}\sum_{A\in\mathcal L_j} b_A ,
                    \quad \theta=\theta_0^{3a-2\beta}<1 .
$$
其中第一项常数与 $\eta,\lambda,k$ 无关。补上三个标签同在一叶的积分，至多再付 $C_\lambda\sum_{D\in\mathcal L_k} b_D$。

对全表使用 (1)，给下盖 $\kappa T_{W_*}(\bar\nu)$。后者不计 $\kappa$ 至少为 $c_1\sum_{j<k}\sum_{A\in\mathcal L_j} b_A$。事实上同一祖先 $A$ 中的三个原位置在抹开后距离至多 $C r_A$。把所有共同祖先的 $G(r_A)$ 相加，按滑动幂及树几何，至多为抹开后三点的直径核乘常数。再用 $p\gtrsim G$ 和 $\nu+\nu'\le2\nu$。先定 $\eta$ 使 $C\eta<c_1\kappa/2$，再定上述 $A_0,\lambda$ 即得 (3) 的极限版。

最后沿任意子列提取整格极限稿所述满测子列。树的各实面坐标在固定深度有联合密度上盖，可依赖 $k$；有限个切轴次序分开。几乎每一组位置若在无穷多行取得，取整位置都趋向同一实位置，(4)–(6) 在接受的行上适用。故加 $\epsilon B_P$ 宽度后，失败位置的测度趋零。由联合密度上盖给 (3)。这一步不以弱收敛断言整份带三点奇性的能量连续。
