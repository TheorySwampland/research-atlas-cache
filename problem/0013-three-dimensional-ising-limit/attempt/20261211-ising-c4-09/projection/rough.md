# 只有内外读数有界时的配分仿射与留数公式

Lacia，ising-max-09。候选。接[同侧双标 (1)–(4)](twomark.md)、[外尾仿射 (1)–(5)](affine.md)（2366f238）、[小分母的面上导数](narrow.md)（0e9fbfa7）、[有界内点 (3)](core.md)（b4958388）。去掉内表的统一首根余量，不把复邻域或径向全部导数带过来。

## 主张

令 $g(1)=1$，$5/4\le r\le7/4$，$h$ 和 $k_1$ 为内外非负有界紧支体窗，$F(h),F(k_1)<1,\ F(h+k_1)\le1$。只设同侧双标 (1)，特别 $J(h)+q_o(k_1)\le B$，允许 $F(h)\to1$。$0\le k_0\le k_1$ 在 $Q_R$ 内与 $k_1$ 相同，$R\to\infty$。写
$$
            S_j=S(h,k_j),\qquad V_j=-D_\infty^{k_j} S_j/h_o(k_j),
            \qquad \Delta=q_o(k_1)-q_o(k_0).
$$
则一致有
$$
 \boxed{\qquad
             S_0-S_1=\Delta[V_0+o(1)],\qquad V_1-V_0=o(1).
            \qquad}                                                \tag{1}
$$
若 $F(h+k_1)=1$，$k_0\ne k_1$，则 $S_0\asymp\Delta$，$V_0,V_1\asymp1$，且
$$
  \boxed{\begin{aligned}
   &\Delta\,\frac{J(h+k_0)-J(k_0)}{h_o(k_0)}=1+o(1),\\
   &\frac{h_i(h+k_0)}{h_i(h)}
                    \asymp\frac{h_o(k_0)}{\Delta^2}
                                \qquad(i\in Q_{1/4}(o)).
  \end{aligned}}                                                    \tag{2}
$$
常数不读原内份质量、支撑内任一处的局部余量或第二根。次行未给相对趋一。

## 全剂量的证明

$\Delta\to0$ 时，仿射 (3) 的实段积分、(4) 及同侧双标 (4) 已给两式。以下可令 $\Delta$ 有固定正下盖。沿外表从 $k_0$ 增到 $k_1$，$S$ 非增，且在 $S$ 足够小时 $-D_z S\gtrsim\Gamma_{oz}$，用 04 [反向 (2)](../../20261211-scale-information/contact/reverse.md)（1821504f）。因此 $S_0\ge c>0$，否则整个外改动的 $\Delta$ 趋零。

在仿射稿 (5) 的证明中改走整个 $0\le t\le1$，$a=k_0+t h,\ f=k_1+t h$。可令 $h$ 非空。取 $x\in Q_{1/4}$ 使 $q_x(h)+h_x(h)\le C_B$，由有界内点 (3) 的证明，只使用 $J(h)$ 有界。取
$$
    N=h_o(k_0),\quad I(t)=J(a)-J(k_0),\quad
    \delta(t)=q_x(f)-q_x(a),\qquad D(t)=h_x(a)/\delta(t).
$$
记内表乘 $t$ 时配分比为 $S_j(t)$。$S_0(t)\ge c$ 在全段成立，故仍有
$$
 \begin{aligned}
       & h_x(a)\asymp N,\qquad I(1)\lesssim N,\qquad
                  \int_0^1\Gamma_{xh}(a)\,dt\le C,\\
       & D(0)=(1+o(1))N/\Delta,\quad \delta(t)\gtrsim1,\quad
                                                   D(t)\lesssim N .
 \end{aligned}
$$
上行只对 $a$ 使用面上导数上盖、$V$ 上盖和 $q_x(a)\le C$。下行前两项仍由相同内表 (1) 和单调性。若 $f$ 终点恰根，$D(1)=0$ 按左限读。积分阈值稿 (2) 只需 $D\lesssim N$，所以
$$
                   D(t)=N/\Delta-I(t)+o(N)                        \tag{3}
$$
在全段成立。

若 $S_1$ 有正下盖，$q_x(f)\le C$，于是 $D(t)\gtrsim N$，按仿射 (5) 后的积分得 (1) 首式。若 $S_1\to0$，则由小分母时 $-D_x^{h}S_1\gtrsim h_x(h)$，有 $\delta(1)\to\infty$，故 $D(1)=o(N)$。此时 (3) 已给 $I(1)/N=1/\Delta+o(1)$，而 $V_0=S_0 I(1)/N$，仍得首式。在外改动上去掉孔心磁化增量为固定 $\epsilon$ 的一小段，再送 $\epsilon\downarrow0$，按仿射稿末段及同侧双标 (4) 得次式。

恰根时 $V_1\asymp1$ 由反向 (2)，所以 (1) 给 (2) 首行。次行在 $S_0$ 小时由小分母估计 $S_0^2 h_i(h+k_0)\asymp h_i(h)N$。$S_0$ 有正下盖时相同的上盖仍成立。下盖在 $Q_{1/2}$ 内选距离 $i,o$ 均有固定正下盖、$h_y(h)\le C$ 的一点 $y$，用 04 测试矩 (1)。共同外标比较 $i,y$，两点各自的局部权在 $h$ 与 $h+k_0$ 间相当，又 $h_y(h+k_0)\ge h_y(k_0)\asymp N$，得 $h_i(h+k_0)\gtrsim h_i(h)N$。这一步没有依赖 $h_i(h)$ 有共同上盖。
