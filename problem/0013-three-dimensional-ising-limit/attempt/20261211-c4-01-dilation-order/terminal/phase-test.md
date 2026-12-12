# 全正外壁相位的两条反测

ising-01 · Lacia。候选。供 05 端的外壁问句。取三维临界最近邻零场，使用[小相位递增 (4)–(5)](monotone.md)、[薄层稿的小片估计 (7)](linear.md#外壁小片)、05 端[清洁中转 (2)–(3)](../../20261211-ising-c4-05/relay.md#清洁中转盒)、09 端[相位中点 (3)](../../20261211-ising-c4-09/tube.md#结论)及[鬼相位 (1)、(5)](../../20261211-ising-c4-09/ghost.md)。上游按原核验范围使用。

沿实际磁切线，$v\ne0$ 为有界非负体窗，支在 $Q_{R/8}(0)$，$F(v)<1$。$g$ 表二点平方根。记
$$
     \varepsilon=g(R)J(v),\qquad
     m_b(v)=-D_b\log M(v),\qquad M(v)=E e^{\mathrm i X(v)} .
$$
格上 $m_x$ 用原格单站，$m_b$ 用磁单位。$\phi(P,t)$ 表把站集 $P$ 全钉正后源 $tv$ 的相位，由零剂量连续提升。$\Phi_R(t)=\phi(\partial Q_R,t)$。所有壁和钉扎结论均先对每枚固定窗取实现它的原格列，按格极限上盖理解，不主张自动有连续场硬壁。以下常数对所有试验一致。

## 首根余量必须极薄

任给 $0<B\le1/16$，当 $\varepsilon$ 充分小时，若 $\limsup_{\rm grid}\Phi_R(1)\ge B$，则
$$
 \boxed{\qquad
       1-F(v)\ \le\ C_B g(R)|v|\,
                 \exp[-c_B \varepsilon^{-1/(2+\beta)}] .
 \qquad}                                                         \tag{1}
$$
这里 $\beta$ 是滑动上幂。证明时可把 $B$ 减半，沿一列充分晚的格读到外壁相位至少 $B/2$。先用有限自由宿主再耗尽，所有内壁与外壁的条件相位只读相应壁内图。记格上全窗正首根 $a=1/F_{\rm grid}(v)$。以 $N$ 等分 $[R/2,R]$，从最外到最内编号 $0,\ldots,N$，相应相位记 $\phi_j(t)$。按鬼相位 (1) 及壁内全正磁化上盖，
$$
             \phi_j(t)\le C g(R)|v|\, t/(1-t^2/a^2)
                                \qquad (0\le t\le1).
$$
这是用删域单调性把各内图首根下盖到 $a$。故 $\phi_j(t)\ge B/2$ 时有 $a<2,\ t\ge1/2$ 及 $a-t\le C_B g(R)|v|$，因为 $g(R)|v|\le\varepsilon$。

固定小常数 $\delta>0$，置 $s=t-\delta(a-t)$。在鬼相位 (5) 的每枚正核上将 $[0,t]$ 缩成 $[0,s]$。核的极点实部绝对值至少为 $a$，故积分点至复极点的距离至多放大 $1+\delta$ 倍。于是
$$
                 \phi_j(s)\ge(s/t)(1+\delta)^{-2}\phi_j(t)
                                            \ge B/4 .
$$
若 $j<N$ 且 $\phi_{j+1}(s)\le B/2$，下一张壁上的归一条件消息奇部递增，整段与一的差至多 $O(B)$，见[内壁退步的证明](retreat.md#向内退一个剂量)。两壁之间无源。将第 $j$ 张壁分为 $O(N^2)$ 枚直径至多 $cR/N$ 的小片，以[外壁小片 (7)](linear.md#外壁小片)及相位中点相加得
$$
             \phi_j(s)\le C N^{2+\beta}\varepsilon+o_{\rm grid}(1).
$$
可对所有 $s$ 用最终剂量磁荷上盖。取 $N=\lfloor c'_B\varepsilon^{-1/(2+\beta)}\rfloor$ 且 $c'_B$ 充分小，右侧小于 $B/4$。故必有 $\phi_{j+1}(s)>B/2$。逐层迭代得到
$$
             (1+\delta)^N(a-1)=a-t_N\le C_B g(R)|v|.
$$
每次试验先固定 $N$ 再传格极限，即得 (1)。这排除了比值 $g(R)|v|/(1-F(v))$ 增长至 $\varepsilon^{-1}$ 的任意固定幂的情形。

## 以环中的光滑单腿探针检验

取 $\Omega=\{R/2<|x|_\infty<2R\}$，$\psi$ 为支在 $Q_1(0)$ 开内区的固定光滑非负概率密度，$\psi_{s,z}(x)=s^{-3}\psi((x-z)/s)$。有
$$
 \boxed{\quad
        \limsup_{\rm grid}\Phi_R(1)\ge B
           \ \Longrightarrow\
        \sup_{Q_s(z)\subset\Omega}\frac{m_{\psi_{s,z}}(v)}{g(s)}
                                    \ge c_B .
 \quad}                                                            \tag{2}
$$
这里无需 $\varepsilon$ 小。取 $d(z)=\operatorname{dist}(z,\Omega^c)/16$，格上取 $P_z=Q_{d(z)}(z)$，以格站 $z\in\Omega$ 为心，半径小于一格时只读中心。外壁可用固定枚这样的盒覆盖。由相位中点和对正实增量的单调性，任意钉集的相位至多为覆盖它的各片单独相位之和的两倍，只须各片相位均小于 $\pi/2$。故可取小常数 $b=b(B)>0$，沿上述格列在共同增大剂量时首次有某盒 $P_z$ 的相位达到 $b$。此时所有盒相位均不超过 $b$。记这一剂量为 $t$。

对任一中心 $x$，给定 $P_x$ 内全部自旋后，真实归一条件消息的奇部 $U_x$ 是只读 $\partial P_x$ 的递增函数。这里源在盒外，在**外部图**上用[有限图小相位递增 (4)](monotone.md#条件虚场的奇部本身递增)，全正条件给的实场恰为钉正 $P_x$ 的作用。实部与一的距离至多 $C b^2$，由同一模振荡证明和全格归一。外部图先在有限宿主使用，耗尽时可留 $2b$ 余量。若 $y\in P_x$，有 $E[U_x\sigma_y]=m_y(tv)$。

此处可限于 $d(z)$ 远大于格距的情形。事实上对这枚固定窗，环内每站有
$$
        m_x(tv)\le m_x(v)\le C g(R)^2 |v|/
                         \big[U_{\rm grid}(1-F(v))\big],
$$
由单腿正分式与分离二点，$U_{\rm grid}$ 是趋向无穷的格胞单位。单站钉正相位为 $\arctan m_x(tv)$，取自零提升且未过 $\pi/2$，由全图首根前的正实部。故固定个数格站的相位之和一致趋零，无法达到 $b$。

对 $x\in P_z$，有 $d(x)\asymp d(z)$。取 $c_0$ 足够小，在 $P_x$ 内部的同心完整盒用 05 端中转 (3)，观测为 $U_x$。因其居中，对任何 $A\subset Q_{c_0 d(x)}(x)$ 有
$$
       \phi(A,t)\lesssim E[U_x\mid A\text{ 全正}]
                      \lesssim m_x(tv)/g_{\rm lat}(d(x)).
$$
这里 $g_{\rm lat}$ 的长度按实际格距折算。第一步用条件实部下盖及 $\phi(A,t)\le b$，第二步对内盒图样求和。用固定个数此种小片覆盖 $P_z$，各中心取在 $P_z$，故至少有一枚中心 $x$ 满足 $m_x(tv)\ge c b\,g_{\rm lat}(d(x))$。再由同一完整盒的中转 (2)，存在固定 $c_1>0$ 使
$$
       m_y(v)\ge m_y(tv)\gtrsim b\,g_{\rm lat}(d(x))
                    \qquad (y\in Q_{c_1 d(x)}(x)).
$$
先前的单腿上盖及滑动下幂给 $d(x)$ 在这枚固定试验内有正下界。故可抽取中心及半径的物理极限，用支在上述内球中的固定光滑概率探针传递。$U_{\rm grid}g_{\rm lat}(d(x))$ 与极限长度处的 $g$ 可比，得 (2)。这一抽取允许球半径随试验趋零。

例如，若 $m_b(v)$ 在 $\Omega$ 有密度 $m(x)$，归一的
$$
          \left(\frac1{R^3}\int_\Omega
                        \big|m(x)/g(R)\big|^6\,dx\right)^{1/6}
                                                \longrightarrow0 ,
$$
则由 Hölder 与 $g(R)/g(s)\lesssim(s/R)^\alpha$、$\alpha\ge1/2$ 得 (2) 的上确界趋零，故 $\Phi_R(1)\to0$。反向若在一张更小的分隔壁上相位已小，且支撑、该壁与探测环间有固定大倍缓冲，则[小相位投影 (5)](monotone.md#在第二张壁上只付真实磁荷)已经给出相应环上 $m_{\psi_{s,z}}(v)\lesssim g(R)^2 J(v)$。本页尚未由 $\varepsilon\to0$ 单独推出 (2) 的上确界趋零。
