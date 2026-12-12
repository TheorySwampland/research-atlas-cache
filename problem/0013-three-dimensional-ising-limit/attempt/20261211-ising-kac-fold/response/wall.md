# 有弱场的环带内，按局部梯度归一的点标预测有固定幂模

本端 Lacia。固定三维最近邻、精确临界、零场无限自由格。使用[有号图样 (1)–(2)][signed]、[任意实背景的赔率 (3)][odds]、[分离接线 (2)][ampl]、[同根上盖 (3)][ledger]、[逐层比较 (1)][layer]与这些稿件的全尺度输入。属于候选推导。以下直接比较两个靠近位置的外壁预测，环带无需留白。局部实际荷只须低于一枚固定小门槛，既不要求沿各层可和，也不需要给出趋零速度。

## 原格式

盒用最大范数。令 $g_r^2=G(0,r e_1)$，$h$ 是非负有限支撑场，$h_s=h\mathbf1_{B_s(o)}$，$Q$ 是磁荷，$b_i=\partial_{h_i}Q$。写
$$
     a_s(i)=b_i(h_s),\qquad
          F_{s,i}(v)= E_{h_s}[\sigma_i\mid \sigma_{\partial B_s(o)}=v] .
$$
壁取内边界。壁上的场不影响 $F$，影响 $a$。记 $\operatorname{osc}$ 为对全部壁图样的振荡。存在模型常数 $e_0,\xi>0,C$，若
$$
          g_l Q\left(h_S\mathbf1_{B_l(y)}\right)\le e_0
                            \qquad(y\in\mathbb Z^3,\ l\ge1),
$$
则对一切 $i,j\in B_{S/8}(o)$，
$$
 \boxed{\qquad
   \operatorname{osc}\frac{F_{S,i}}{a_S(i)}\le Cg_S,\qquad
   \operatorname{osc}\left(\frac{F_{S,i}}{a_S(i)}
                    -\frac{F_{S,j}}{a_S(j)}\right)
          \le Cg_S\left(\frac{|i-j|}S\right)^\xi .
 \qquad}                                                         \tag{1}
$$
特别允许 $a_S(i)$ 或 $a_S(j)$ 任意小。后文的[两枚外标](normalized.md)会先对任意外部场用 $a_S$，再给出何时可换为全场 $b$。以下只用 $h_S$。

## 分离两组的微扰

对 $r\ge1$、$R=Br\le S$，$B$ 为充分大固定整数。用 $T$ 表在 $h_R$ 下从 $\partial B_r(o)$ 上的函数取条件期望至 $\partial B_R(o)$。把场分成
$$
        u=h_{2r},\qquad v=h_{R/2}-u,\qquad w=h_R-h_{R/2}.
$$
取 $B$ 为二的幂避免此处取整。若一枚场 $p$ 支在 $B_R(o)$ 内，观察站集 $A$ 到其支撑距离至少 $r/2$，则在任意共同实场上加入 $p$ 后，$A$ 上图样律的密度比在
$$
                         1+[-C_B e_0,C_B e_0]                      \tag{2}
$$
内。允许另有共同固定的外壁，$p$ 和 $A$ 皆避开固定站。只在 $0\le p\le h_S$ 时使用这个结论。

证明时在作用站各添一枚叶，叶键为剂量。全正固定叶给加入场，自由叶给原场。由[任意背景赔率][odds]，只须给出撤去共同场后两组各自接线的二点上盖。已固定壁可删去，最后用 GKS 恢复原格上盖。将 $p$ 的支撑切成至多 $C_B$ 枚小盒，半宽小于 $r/(20M)$，$M$ 为[分离接线][ampl]的常数。固定接线后的 $A$ 点，以全叶同号给它的磁化用 GHS 按小盒分开。对一枚小盒，再将包围它的 $M$ 倍盒壁和 $A$ 接成同一点。GKS 只增加对应的二点，最近邻性使壁外对两种壁符号只给相同因子。于是由分离接线和小盒的磁荷上盖，每枚至多 $Ce_0$。若 $r$ 低于固定取整门槛，分成单站，单站的 $\tanh p_i\le C e_0$ 即可。先取定 $B$，再令 $e_0$ 足够小就得 (2)。特别地

* 由 (2) 取 $A=\partial B_r(o)$，固定外壁 $\partial B_R(o)$，删除 $v$ 使 $TF$ 逐图样改变至多 $C_B e_0\operatorname{osc}F$。
* 取 $A=\partial B_R(o)$，不固定壁，删除 $u+v$ 时该壁上的边际密度比亦满足 (2)。

## 一层的主方向

令 $d=g_R/g_r$，$\ell$ 为零场磁荷泛函，$U=e^{\sigma(u)}/E e^{\sigma(u)}$。对内壁的函数 $F$ 置
$$
 c_F=E_u F,\qquad \lambda_F=\ell(U(F-c_F)),\qquad
 \varphi(v')=E_w[\sigma_o\mid\sigma_{\partial B_R(o)}=v'].
$$
则 $|\lambda_F|\le C\operatorname{osc} F/g_r$，$\|\varphi\|_\infty\le Cg_R$。后式可先条件到半径 $R/2$ 的无场内盒。存在 $\gamma>0$，对任意所需的小常数 $\delta>0$，先取 $B$ 足够大再令 $e_0$ 足够小，有
$$
                 \|TF-c_F-\lambda_F\varphi\|_\infty
                         \le\delta d\operatorname{osc} F.           \tag{3}
$$
确实删去 $v$ 后，$TF-c_F$ 为 $w$ 下条件到外壁的 $U(F-c_F)$ 和 $U$ 两个均值的商。先在中间壁 $\partial B_{R/2}$ 条件化，内部的参考律是零场。由[有号图样 (1)][signed]，分母为 $1+O(d)$，分子为 $\lambda_F$ 乘中心的零场条件预测，加至多 $C d B^{-\gamma}\operatorname{osc} F$ 的逐图样误差。再向外壁取条件期望得主项，误差至多 $C d(B^{-\gamma}+d)\operatorname{osc}F$。补回 $v$ 花费 (2) 给出的 $C_B e_0\operatorname{osc}F$。滑动幂使 $d\to0$ 且固定 $B$ 时 $d$ 有正下盖，得 (3)。

对外壁的函数定义
$$
        A_R(L)=\ell(W_{h_R}(L-E_{h_R}L)),\qquad
               W_p=e^{\sigma(p)}/E e^{\sigma(p)} .
$$
有 $|A_R(L)|\le C\operatorname{osc}L/g_R$，并且
$$
            A_R(F_{R,i})=a_R(i),\qquad A_R(\varphi)\ge1/2 .         \tag{4}
$$
第一式用给定外壁后的最近邻分隔。第二式先把 $h_R$ 换成 $w$，则左侧恰为 $b_o(w)$，因 $w$ 只在一枚固定倍率环内，[同根上盖 (3)][ledger]给 $b_o(w)\ge1-C e_0^2$。恢复 $h_R$ 时只用外壁边际的 (2)。具体说，$A_R(L)$ 等于壁上 $L$ 与零场给定该壁图样的远端系数之间的协方差，壁律取 $h_R$ 下的边际。后一个函数上确界 $C/g_R$，由有号图样。故改变至多 $C_B e_0$。

令 $\psi_R=\varphi/A_R(\varphi)$。由 (3)–(4)，对任意 $F$ 有
$$
   \operatorname{osc}\big(TF-A_R(TF)\psi_R\big)
       \le C\delta d\operatorname{osc}F,\qquad
   |A_R(TF)|\le C\operatorname{osc}F/g_r .                         \tag{5}
$$
此处及以下未标下标的 $C$ 可与充分大的 $B$ 无关。

## 归一化及迭代

若 $i\in B_{r/2}(o)$，则
$$
                 1\le a_r(i)/a_R(i)\le2 .                         \tag{6}
$$
事实上先删去 $i$ 自身的场，用[逐层比较][layer]从 $B_{r/2}(i)$ 向外加至包含 $B_R(o)$，实际新增环数至多 $C(1+\log B)$，每层对数损失至多 $Ce_0^2$。可取起始半径向下舍至二幂，保留任意部分场，应用时只对 $h_R$ 的截断操作。更精确地，若 $r=1$ 则先保留空表。恢复本站时，$p=\tanh h_i\le C e_0$，站梯度乘 $(1-p^2)/(1+p m_i^{\circ i})^2$，其中 $m_i^{\circ i}$ 是未加本站时的均值。故依 $B$ 缩小门槛可得 (6)。下盖用 GHS。

写 $L_{s,i}=F_{s,i}/a_s(i)$。由分隔，$TF_{r,i}=F_{R,i}$。以 (5) 和 (6) 得
$$
       \frac{\operatorname{osc}(L_{R,i}-\psi_R)}{g_R}
                      \le C\delta\frac{\operatorname{osc}L_{r,i}}{g_r}.
                                                                    \tag{7}
$$
先用同心于 $i$ 的各盒从小向大迭代。半径一时 (1) 首式有绝对上盖，只需有限站数及小 $e_0$。$\operatorname{osc}\psi_R\le Cg_R$，故在 $C\delta<1/2$ 时沿 $B$ 的整数幂得到统一上盖。对任意半径 $s$ 和 $i\in B_{s/2}(o)$，内接一枚以 $i$ 为心、半径为 $B$ 的幂的盒，半径至少 $s/(4B)$。条件期望不增加振荡。两份梯度用 (6) 的同一证明比较，滑动幂控制 $g$ 之比。$s=1$ 单独处理。因而有上盖 $C_B g_s$。在下一步沿 $R=Br$ 迭代时，需使常数不依赖 $B$。只对满足 $i\in B_{s/2}(o)$ 的 $s=B^l s_0$ 使用 (7)，取起始半径 $s_0$ 处刚证的 $C_B$。迭代 $n_B$ 次后即有绝对上盖，$n_B$ 是依 $B$ 的固定整数。之前有限步只需上盖 $C_B$。

若 $i,j\in B_{r/2}(o)$，令 $D_r=L_{r,i}-L_{r,j}$，则有恒等式
$$
             D_R=\frac{a_r(i)}{a_R(i)}
                     \left(TD_r-A_R(TD_r)L_{R,j}\right).
$$
在右侧减加 $A_R(TD_r)\psi_R$。由 (5)–(7)，一旦 $\operatorname{osc} L_{r,j}\le Cg_r$ 具有绝对上盖，就有
$$
                  \frac{\operatorname{osc}D_R}{g_R}
                          \le C'\delta\frac{\operatorname{osc}D_r}{g_r}.
                                                                    \tag{8}
$$
先令 $\delta$ 充分小使 $C'\delta<1/2$，再固定 $B,e_0$。以上绝对上盖可预定为 (7) 中 $\psi_R$ 对应的常数的三倍加一。

对 (1) 中两个不同的站，先以 $i$ 为心从半径 $2|i-j|$ 向外迭代，终止在不超过 $S/2$ 的最大该链半径 $s$。若 $|i-j|>S/4$ 只需首式，否则 $s>S/(2B)$。之前固定 $n_B$ 步的粗界吸入总常数。末步到原中心的 $B_S(o)$ 可直接按条件期望传递，使用 (8) 前的恒等式。此时 $T$ 不增加振荡，$|A_S(TD_s)|\le C\operatorname{osc}D_s/g_S$，$L_{S,j}$ 已有粗上盖，而 (6) 的证明使梯度比有定界。以上内盒都包含于 $B_S(o)$，每次实际使用的场只是原场限制，故 (2) 的前提足够。由有效步数至少 $\log_B(S/|i-j|)-O_B(1)$，得到 (1)，可取 $\xi=\log_B2$。

即使外壁本身带任意强的外来场，条件预测仍相同。只有归一化的 $a_S$ 使用了原先的弱内场。用原格半径 $\lfloor S\rfloor$ 不改变结论，在切线传递时把位置略向盒内部收紧即可。

[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[odds]: ../../20261211-tangent-uniqueness/box/posterior.md
[ampl]: ../amplitude.md
[ledger]: ../../20261211-ising-c4-09/cosine/ledger.md
[layer]: ../../20261211-ising-c4-09/cosine/increment.md
