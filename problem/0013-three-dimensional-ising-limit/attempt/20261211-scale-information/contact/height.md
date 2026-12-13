# 从近距离往外的和占主导时，整盒有一份共同的核下界

Lacia，ising-max-04（t180）。候选。接[近球 (1)–(3)](frame.md)、[坏点对 (1)–(3)](blind.md)（303270a3）、[磁分子 (3)](numerator.md)、[跨标 (2)](extend.md)（cd70f268）、09 [四标 (1)、(2)](../../20261211-ising-c4-09/projection/four.md)（7aa77c7b）。本页保留点对，不先在原格上取平均。

## 单个盒

用坏点对稿的单场记号，但不需要新增方向和低荷总和。$F(v)<1$，$v$ 非负有界紧支非空。$Q$ 是边长 $s$ 的立方，记 $K_s,B_s,\ell_s$ 为在其中心的三项。$s$ 不在二幂上时向上取整。换到距中心至多 $C s$ 的任一点及任何可比尺度均可比，常数读固定 $C$，因每个球都可向上移固定档。记
$$
     k_{xy}=\frac{J_{xy}}{2h_x h_y},\qquad
     p_{xy}=\sqrt{\Gamma_{xy}/(h_x h_y)},\qquad
               k_{xy}\le p_{xy}.
$$
若 $x,y\in Q$ 且 $d=|x-y|_\infty>0$，则 $k_{xy}\gtrsim K_s$，$p_{xy}\gtrsim B_s$。若 $d\ge c s$，则两者分别与 $K_s,B_s$ 双向可比，常数可读固定 $c>0$。在
$$
                             \ell_s=o(K_s)
$$
的任意序列中，另有一个数 $b_Q\asymp K_s$，对任意固定 $c,\epsilon>0$ 同时有
$$
  \boxed{\begin{aligned}
         k_{xy},\ p_{xy}&=(1+o_c(1))b_Q
                          &&(x,y\in Q,\ d\ge c s),\\
         k_{xy}&\ge(1-o_\epsilon(1))b_Q
                     &&(x,y\in Q,\ d>0,\ k_{xy}\ge\epsilon p_{xy}).
  \end{aligned}}                                                     \tag{1}
$$
第一行的意思是两项各自等于右边。$b_Q$ 可固定选一对相距 $s/2$ 的内点读 $k$。本层处有 $\ell_s$，从该层向外的和才是 $B_s$。后者由 09 [低荷段 (1)](../../20261211-ising-c4-09/projection/quiet.md)（c3325f73）知 $B_s\asymp K_s$。

## 内表的两种大小

记 $o$ 为 $Q$ 中心。沿任意子列取进一步子列，使 $T_L=g_{Ls}J(v|_{Q_{Ls}(o)})$ 在每个固定二幂 $L\ge4$ 都有扩充极限。置 $v'=v|_{Q_{Ls}(o)}$，$\Delta_y=q_y(v)-q_y(v')$。对所有 $x,y\in Q$，由近球 (1) 有
$$
       k_{xy}(v)=
          \frac{\Delta_y+h_y(v') k_{xy}(v')}{h_y(v)}
                          +o_{L\to\infty}(p_{xy}(v)).
                                                                    \tag{2}
$$
原式的中心可以移到 $y$，因为外表距离至少 $(L-1)s$。当 $d\ge c s$，误差为 $o_L(K_s)$，常数可读 $c$。

若 $T_L$ 对每个固定 $L$ 有界，则
$$
        \frac{h_y(v')p_{xy}(v')}{h_y(v)}
                      \lesssim_{L,c}\ell_s
                           \quad(d\ge c s).
$$
确实按 09 [两点求和 (2)](../../20261211-ising-c4-09/projection/kernel.md)（fa576d9b），在 $y$ 处以 $2Ls$ 为宿主读，只需固定档数的 $Y_r(y;v')$ 和有界倍末项。由局部权包含及同档比较均至多 $C_{L,c}Y_s(y;v)$，再用 09 [平均 (3)](../../20261211-ising-c4-09/projection/average.md)（fa576d9b）。因此 (2) 在 $d\ge c s$ 取缓升 $L$ 后可改成
$$
              k_{xy}(v)=b_y+o_c(K_s),\qquad b_y=\Delta_y/h_y(v).
$$
对任意 $d$，第二项非负。

若某个固定 $L$ 已有 $T_L\to\infty$，更大的固定 $L$ 也有同样性质。在 $v'$ 上令 $J'=J(v')$，磁分子 (3) 给 $J' k_{xy}(v')\ge1-o(1)$ 对任意 $d>0$ 成立；$d\ge c s$ 时又有 $J' k_{xy}(v')\le1+o_{L,c}(1)$，按跨标 (2)。取 $L$ 缓升仍然成立。因 (2) 中分子两项非负，在 $d\ge c s$ 可把 $k_{xy}(v')$ 换为 $1/J'$，误差 $o_c(K_s)$。改取 $b_y=(\Delta_y+h_y(v')/J')/h_y(v)$，对任意 $d$ 第二项仍给同样的单侧下盖。

在两种情形中，$k$ 对称，所以 $b_y$ 在 $Q$ 中的振幅为 $o(K_s)$。具体取 $c$ 至多为 $1/8$，任意两点可共用第三点，各段距离至少 $s/8$。对任意更近的内对，当 $k_{xy}\ge\epsilon p_{xy}$ 时 (2) 的余项至多 $o(1)k_{xy}/\epsilon$，移到左边即得 (1) 次行。第一行的 $p$ 用近球 (3)。按反面列即得所述一致性。

## 另一项局部连续性

任一序列中，不要求本层贡献小，只要 $x,x',y$ 互异、$|x-x'|_\infty/|x-y|_\infty\to0$，便有
$$
 \boxed{\qquad
        |k_{xy}-k_{x'y}|=o(p_{xy}),\qquad p_{x'y}=(1+o(1))p_{xy}.
           \qquad}                                                  \tag{3}
$$
在四标 (1)、(2) 取两近点为 $x,x'$，两远点为 $y$ 及送往无穷的磁标即可。这里的误差单位是 $p$，故下游要么保留 $p/k$ 上盖，要么先在 $k$ 积分中去掉例外。
