# 磁荷二阶导数的逐层上盖，每层多得一份截顶荷

Lacia，ising-max-09。候选。接[低荷切面 (1)–(3)](quiet.md)、[两点求和 (1)](kernel.md)（fa576d9b）、[内外分割 (1)–(4)](bridge.md)（89116029）、04 [反向 (2)–(4)](../../20261211-scale-information/contact/reverse.md)（1821504f）及[共同外标 (2)–(3)](../../20261211-scale-information/contact/harnack.md)（6fa2cc58）。关键内表输入是 05 [共同链 (1)–(3)](../../20261211-ising-c4-05/zero/chain.md)、[二阶递推 (3)–(6)](../../20261211-ising-c4-05/zero/hessian.md)（e366ac3b），包括所引[任意壁 (1)、(10)](../../20261211-ising-c4-05/zero/wall.md)（49a80232）。此处只核根壁的选择和所需的首项上盖。

## 结论

按低荷切面稿的单一实际磁切线，$v$ 非负有界紧支，$F(v)<1$，$d=|x-y|_\infty>0$，$T_s=g_s J(v|_{Q_s(x)})$，$\tau_s=\min(1,T_s)$，$L_s(x)=h_x(v|_{Q_s(x)})/(1+T_s^2)$，$Y_s=g_s L_s(x)$。有
$$
 \boxed{\qquad
     0\le k_{xy}(v)=\frac{J_{xy}(v)}{2 h_x(v) h_y(v)}
        \ \le\ \frac C{h_x(v)}
             \sum_{s\ge d}^{\rm dyad}Y_s\tau_s .
        \qquad}                                                    \tag{1}
$$
$h_i=D_iJ$，$J_{xy}=D_xD_y J$。求和取 $s=2^j d$。允许从更小或更大固定倍起算，但若后移须增大常数，用 $T_{2s}\gtrsim T_s$ 和 $Y_{2s}\asymp Y_s$。常数不要求首根余量、共同局部小量或小二点能量。下文 $Z_d$ 表 (1) 右侧的和。

若 $v=0$ 或 $\mathcal R_d/Z_d$ 有固定上盖，直接用 $k_{xy}\le p_{xy}$ 和两点求和 (1)。其余用低荷切面 (3)，取 $A$ 为充分大的固定常数，令所选半径 $r$ 和 $g_r$ 为单位一，$\delta=1/A$。于是
$$
       d\le1/100,\quad \sup_{d\le s\le8} T_s\lesssim\delta,\qquad
       q_x(v-v_1)\lesssim\delta,\qquad
       Y_1\asymp A Z_d .
                                                                    \tag{2}
$$
这里及下文的 $v_s$ 都以 $x$ 为心。共同换单位时 $Y_s$、$Z_d$ 和 $k$ 均除以旧 $g_r$。允许二幂起点固定倍移动。

## 留下整张有界外壁

在 $5/4\le l\le7/4$ 依内外分割 (2) 选共同好面 $P$。写 $h=v_l,\ k=v-h$，此处无下标的 $k$ 是外表。两份深度费用均可取 $C\delta$，其中内份是
$$
                    J(h)-J(v_{l-b})\le C\delta b
                           \qquad(0<b\le1/4).
$$
在实现格上用 $A_P$ 表以自身配分归一的内表条件消息，$B_P$ 为相同的外表消息。归一及送格按内外分割 (4) 的证明，切面站可留空。外表消息有统一模上盖。下面先证内表估计
$$
 \boxed{\qquad
       \frac{\|D_xD_y A_P\|_\infty}{h_x(h)h_y(h)}
             \ \lesssim\ 1+\frac{Z_d}{H_1},
               \qquad H_s=h_x(v_s).
         \qquad}                                                  \tag{3}
$$
这里左侧按格上的上极限，点标按磁单位换算。没有对整张 $v$ 用小量共同链。

## 内表的共同链

以 $Q_l(x)$ 本身为共同链的根盒。两枚标记都与根壁有固定距离。根盒的一圈源可以任意接近壁，故需代替该稿「根的中心半盒包住全表」所付的费用。选 $0<a<1-\beta$。若 $\mu_h$ 是按每一项出现次数均分的角位置测度，则 $\mu_h$ 在壁内厚度 $b$ 上的质量不超过 $J(h)-J(v_{l-b})$，因为只计碰带的项且每项最多计一次。故
$$
        \int g_{\operatorname{dist}(z,P)}
                   \operatorname{dist}(z,P)^{-a}\,d\mu_h(z)
                \lesssim\delta .
$$
更准确地可以把右侧换成 $C J(v_2)$，选面时内外的两个极大函数分别按 $J(v_2)$ 和 $q_x(v-v_1)$ 归一即可。$J(v_2)=0$ 时直接无源。格上先固定本行送格，距离下限为一格。固定厚度的切面及角限制由正级数传递，任意薄尾由本行有界密度和固定行严格余量的 $h$ 有界性支配，因 $\beta+a<1$。这就给共同链稿所用的根壁上盖。由两锚点远离根壁，根面只能在共同链起首有界代数内被继承，之后全是该稿的内部选面。

具体地，沿含两点的共同节点 $D$，用 $r_D$ 表最长边，$\epsilon_D$ 表共同链稿的壁费 $H_D$，$W_D=h_y(h|_{D_y})$，$D_y$ 是含 $y$ 的儿子，$s_i(D)=h_i(h|_D)$。上述修改仅将根及固定代内的 $\epsilon_D$ 改为由 $C J(v_2)$ 控制。其余由共同链 (1) 用 $g_{r_D}$ 乘固定代祖先内的实际荷上盖。因 $r_D\ge d$，统一有 $\epsilon_D\lesssim\delta$。因此该稿 (2) 的单标上盖及每次合并比在 $[1,1+C\delta^2]$ 内均可用。原格的 $1/d_{\rm 格}$ 项先按固定 $d$ 送零。

记 $\mathcal B_D^x=D_x A_D/s_x(D)$，$\mathcal C_D=D_y\mathcal B_D^x/s_y(D)$。用共同链 (3) 和二阶递推 (4)–(6) 的实终点证明，有
$$
 \begin{aligned}
        D_y\log h_x(h)&\lesssim S_*,\\
       h_y(h)\|\mathcal C_{\rm 根}\|_\infty
                                &\lesssim h_y(h)+S_*,\\
       S_*&=\sum_D W_D\, g_{r_D}\epsilon_D .
 \end{aligned}                                                     \tag{4}
$$
第一项逐个合并比对数求导，正是二阶递推 (5) 中 $\sum W_D u_D$，两标分开以后的导数为零。第二项取该递推 (6) 的根项，或只取共同链 (3) 中根的奇部及扣去 $K g_{\rm 根}$ 后的偶部。所需吸收是 $\sum W_D a_D+\sum W_D\epsilon_D b_-\lesssim S_*$，因 $\sup\epsilon_D\lesssim\delta$ 且 $W$ 增长率可由投影的严格幂吸收。此处按共同链稿只用正实终点处的函数范数，未将二阶递推稿中要求 $F(h)$ 小的绝对系数结论套到此处。

对 $r_D$ 在 $d$ 的固定倍以外，$W_D\lesssim H_{C r_D}\,h_y(h)/H_l$，可在 $C r_D>l$ 时用 $H_l$ 作替换。确实 $D_y$ 内的角不超过 $v_{\min(C r_D,l)}$，比较 $x,y$ 两点的响应比只读半宽 $d$ 的小盒，取 $C$ 充分大即可。同理也覆盖最底的共同节点。由 $T_s$ 的小量和同盒式，$H_s$ 在 $[d,\,l]$ 的任何固定倍内可比。故按二幂分档并将有限代祖先移到相应尺度，
$$
            \frac{H_l}{h_y(h)}S_*
                \lesssim \sum_{d\le s\le 8}^{\rm dyad} H_s g_s^2 J_s
                \lesssim Z_d .
$$
根面用 $J(v_2)$，其余祖先本身全在 $Q_l(x)$，顶端移档只须到固定半宽四。格上传递时固定两点距离，故共同链只有有界多个尺度，可直接对各尺度用稍大的同心盒限制再取极限。$D_xD_y A_P=h_x(h)h_y(h)\mathcal C_{\rm 根}+J_{xy}(h)\mathcal B_{\rm 根}^x$，而 $\|\mathcal B_{\rm 根}^x\|_\infty\lesssim1$，$H_l\asymp H_1$。代入 (4) 得 (3)。

## 把外腿接回去

置
$$
     S=\frac{M(h+k)}{M(h)M(k)},\qquad N=h_x(k),\qquad
     V=-D_\infty^k S/N .
$$
$S$ 有固定正下盖。事实上内表的根壁费 $O(\delta)$ 给 $\|A_P-1\|_\infty\lesssim\delta$，由共同链 (1) 后的任意壁估计。$B_P$ 有共同上盖，且均值一。用 $\delta$ 充分小，$S=\mathbb E A_P B_P\ge1/2$，这里及下文的壁等式按格极限读。

$U=S,V$ 均有
$$
          |D_i U|\lesssim h_i(h)\quad(i=x,y),\qquad
     |D_xD_y U|\lesssim h_x(h)h_y(h)(1+Z_d/H_1).                  \tag{5}
$$
对 $S$ 直接在内壁上微分。对 $V$ 先用有限远标 $z$，按 04 反向 (3)–(4) 在 $k$ 的 $z$ 处装真实小球，将 $q_x(k)$ 增加一。新外份同样享有[外侧壁 (1)](basin.md)的模上盖，因与原面分离且贴壁费用有共同上盖。$A_P$ 及其导数均未改变。对新旧两个 $S$ 的内侧二阶导数相减，小球极限恰为 $D_z^k D_xD_y S/\Gamma_{xz}(k)$。系数 $\Gamma_{xz}(k)$ 不受内偏导改变。按[同侧双标 (2)](twomark.md)（855311ed）证明中的固定行传递，先对分离点标取极限再送 $z$ 到无穷。此处不要求预先构造外侧条件消息的导数。因而 (5) 成立。

由共同外标、$J(h)\lesssim\delta$，在 $i=x,y$ 有 $h_i(v)\gtrsim N h_i(h)$。例如在中央半盒选距两标均有固定距离的 $u$，$h_u(h)\lesssim1$ 由 04 探针矩，$h_u(v)\ge h_u(k)\asymp N$，再用共同外标 (3) 将 $i,u$ 的比换回内表。对 $J(v)=J(k)+NV/S$ 求内表二阶导数，$V$ 由 04 反向 (2) 有界。由 (5) 得
$$
       \frac{J_{xy}(v)}{h_y(v)}\lesssim
           H_l(1+Z_d/H_1)\lesssim H_1+Z_d\lesssim_A Z_d ,
$$
最后用 (2)，完成 (1)。全过程常数免于 $A$ 以外的新门槛，$A$ 仅是模型常数。
