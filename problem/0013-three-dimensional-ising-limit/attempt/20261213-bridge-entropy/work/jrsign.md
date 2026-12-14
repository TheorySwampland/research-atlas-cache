# 真正的定号区间与边际长端的普适常数

## 1　结论

沿用[邻近尺度控制 (1)–(7)](jrdiss.md)中 $E_X,N_X,J_X,G_X,P_a,Q_a$ 的记号和全部候选前提，另用[双标记 Ward (4)–(5)](jrward.md)及[端点选择 (1)–(3)](selection.md)。以下为纸面候选。$X=X_v$ 仍是非固定实际律，短端固定，最高作用能量 $h<2$。$E_X>0$ 处处成立。取
$$
  g(u)=\sqrt{(1-u^2/4)_+},\qquad
  K(u)=\frac{1-g(u)}u,\qquad
  K_*(u)=\int_1^\infty v^{-3} K(u/v)\frac{dv}v .
$$
两个核都严格正，均可比于 $\min(u,u^{-1})$。沿任意满足 $E_X(s)\to0$ 的尺度列，
$$
 \boxed{\begin{aligned}
 N_X(s)&=-2\pi V\int K(r/s)E_X(r)\frac{dr}r
                                          +o(P_\gamma(s)),\\
 J_X(s)&=-2\pi V\int K_*(r/s)E_X(r)\frac{dr}r
                                   +o(P_\gamma(s)+Q_1(s)).
 \end{aligned}}                                                    \tag{1}
$$
$\gamma>0$ 可取前稿第 3 节所用小指数，积分无上下限时为全正轴。特别在
$$
                  P_\gamma(s)\le C_*[P_1(s)+Q_1(s)]                 \tag{2}
$$
的任何固定 $C_*$ 范围内，$E_X(s)$ 充分小时，$N_X(s)$ 和 $J_X(s)$ 都严格负，负值大小与 $P_1(s)+Q_1(s)$ 可比。即在此区间，扣除平直真实曲率系数后的三球压差 $G_X$ 沿伸缩**严格下降**。

如果长端趋于固定律且其到达能量为三，便无须另假设 (2)。此时有
$$
 \boxed{\quad
             \lim_{s\to\infty}\frac{N_X(s)}{E_X(s)}
                       =-\frac{\pi^2 V}{2},\qquad
             \lim_{s\to\infty}\frac{D G_X(s)}{E_X(s)}
                       =-\frac{\pi^2 V}{6} .
                 \quad}                                           \tag{3}
$$
从而边际长端最终严格下降，
$$
     G_X(s)-G_X(\infty)\sim\frac{\pi^2 V}{6}
                              \int_s^\infty E_X(r)\frac{dr}r .
$$
这里的边际指**长端**的能量。短端仍取此前能做实际内核识别的 $h<2$。

## 2　用弦长体积因子解出二点主项

在[双标记稿 (5)](jrward.md)固定欲估的半径 $s$，沿半径 $S\ge s$ 微分。取 $\chi$ 光滑紧支于 $(0,2)$，把原式的权改为
$$
             w_S(d)=d^2\chi(d/s)\frac{g(d/s)}{g(d/S)} .
$$
固定物理弦长 $d$ 微分时，
$$
              \partial_{\log S} w_S(d)
                        =-\frac{d^2}{4S^2-d^2}w_S(d) .
$$
恰好抵消 (5) 第一行的几何项。于是
$$
 \begin{aligned}
  &\frac1{Vs^3}\int d_{xy}^2\chi(d_{xy}/s)\,d C_s(x,y)\\
  &\hspace{15pt}=
        \int_{\mathbb R^3}|x|^2\chi(|x|/s)g(|x|/s) C_X(|x|)\,dx
           -\int_s^\infty \frac1{VS^3}
                 \int w_S(d_{xy})\psi_{xy}(z)\,d C_S^{(3)}
                                                          \frac{dS}{S}.
 \end{aligned}                                                     \tag{4}
$$
$C_X$ 是平直迹二点，$C_s,C_S^{(3)}$ 是三球分离测度。下行第一项由[真实半径 (7)](jrradius.md)匹配。权的导数满足同一份壳估计，常数允许依赖 $\chi$ 离两个端点的距离。双标记证明对一切 $d<2S$ 均成立，在支撑内 $1+x\cdot y$ 有依 $\chi$ 的正下界，所以允许 $S$ 与 $s$ 可比。

下面证明 (4) 的三阶项乘 $s$ 是 $o(P_\gamma(s))$。沿所考察尺度列，归一实际切线距固定集趋零，故任意固定倍率紧段上 $E_X$ 一致趋零，由紧性与连续性即可。由[邻近尺度稿 (6)](jrdiss.md)，同样区间内的曲球振幅 $a(c s)$ 趋零，且 $a(c s)^2\le C_c P_{2\gamma}(s)$，此处取固定 $c<1$。

在 $z$ 比 $x,y$ 的间距更近地靠近其中一端时，记最近距为 $u\ll s$。按[双标记稿第 3 节](jrward.md)交换两个近点。两个近标记保留 $a(c u)^2$，第三标记保留 $a(c' s)=o(1)$。按[邻近尺度稿 (7)](jrdiss.md)的求和，这部分在乘 $s$ 后至多 $o(1)P_{2\gamma}(s)$。其余区最近距可比 $s$，最远距 $r\gtrsim s$，三标记上盖中可保留 $C P_{2\gamma}(s)a(c r)$。将 $\psi$ 上盖 $(r/S)^2$ 先对 $S\gtrsim r$ 积分，至多固定常数。余下按 $r$ 的二幂档只需付
$$
          C P_{2\gamma}(s)\sum_{r\gtrsim s}(s/r)^e a(c r) .
$$
每个固定倍率项趋零，且有共同几何上盖。于是三阶项得证。这正是同时控制第三枚标记的好处；单有二点非负不足以把几何项分离出来。

## 3　两个端点都能在相对误差内裁去

靠零端 $t\le \epsilon s$，由[邻近尺度稿 (7)](jrdiss.md)积分后求和，三球与平直的差乘 $s$ 后至多
$$
         C \epsilon^{e-1-2\gamma} P_{2\gamma}(s).
$$
在平直积分额外乘 $g(t/s)$ 只多 $O((t/s)^2)$，同样可删。可取按二幂伸缩的光滑截尾使各固定形状的常数一致。

在 $2-\epsilon<d/s<2$，两标号相距可比 $s$，由[任意壁 (5)](jrwall.md)及前稿 (6)，二点密度模至多 $C s^{-6} P_{2\gamma}(s)$。在三球上物理弦长为 $d$ 的径向体积为 $4\pi d^2 g(d/s)\,dd$，因此这段带权贡献乘 $s$ 后至多 $C\epsilon^{3/2}P_{2\gamma}(s)$。平直乘 $g$ 后亦然，因 $r\ge s$ 时 $E_X(r)\le (r/s)^6 E_X(s)\le C P_{2\gamma}(s)$ 于此段。更远处 $g$ 已为零。先固定 $\epsilon$ 在中间应用 (4)，再送 $\epsilon\downarrow0$，得
$$
 B_v(s)=2\pi V s \int_0^\infty g(r/s) r^{-2} E_X(r)\,dr
                                                    +o(P_\gamma(s)).
$$
减去 $2\kappa_Xs$ 正得 (1) 首式。零端截尾和近端交换只需要 $2\gamma<e-1$。

按[邻近尺度稿 (2)](jrdiss.md)，(1) 第一式的误差即使不靠近固定集也至多 $C P_\gamma(s)$，因为 $K(u)=1/u$ 在 $u\ge2$，且 $[1,2]$ 的能量由 $C E_X(s)$ 控制。将其对未来 $t\ge s$ 用 $(s/t)^3d\log t$ 积分。固定倍率 $[s,Ls]$ 上小量对 $P_\gamma(t)$ 一致，由尺度列反证。全正核作用于 $P_\gamma$ 恰给 $[P_\gamma(s)+Q_3(s)]/(3+\gamma)$。对于 $t>Ls$ 的尾，交换 $r,t$ 积分，得到至多
$$
             C L^{-2}\,[P_\gamma(s)+Q_1(s)] .
$$
例如 $r\le Ls$ 时抽出 $L^{-3}(r/(Ls))^\gamma$，在 $s\le r\le Ls$ 可上盖为 $L^{-2}(s/r)$。$r>Ls$ 时直接有 $(s/r)^3\le L^{-2}(s/r)$。故先固定 $L$ 再送无穷给出 (1) 第二式。

## 4　边际能量

由[端点选择 (1)](selection.md)，若长端能量为三，则固定 $u>0$ 时 $E_X(us)/E_X(s)\to1$，且 $d\log E_X(s)/d\log s\to0$。因此对任意 $0<\beta<\gamma$，
$$
          E_X(us)/E_X(s)\le C_\beta \max(u^\beta,u^{-\beta})
$$
对所有充分大 $s$ 和全部 $u>0$ 成立。两尺度均足够大时直接积分对数导数，其余用 $E_X$ 的共同上盖和 $E_X(s)\gtrsim s^{-\beta}$。故 (2) 自动成立，(1) 的误差均为 $o(E_X(s))$。最后按支配收敛和 Tonelli，
$$
   \int_0^\infty K(u)\frac{du}u
      =\int_0^\infty\frac{1-g(u)}{u^2}du
      =\frac14\int_0^2\frac{du}{\sqrt{1-u^2/4}}=\frac\pi4,\qquad
   \int_0^\infty K_*(u)\frac{du}u=\frac\pi{12}.
$$
得 (3)。有限终值由[邻近尺度稿 (3)](jrdiss.md)，故最终渐近可再积分。

本稿没有证明 (2) 在每个小能量时刻都成立。若平直能量在刚刚过去的若干档快速塌缩，带较慢指数的过去项可能远大于对称主项。也没有确定轨道离开固定集时各中间段的符号。因而这是一个有物理方向的局部结论，仍不能排除大幅回访。
