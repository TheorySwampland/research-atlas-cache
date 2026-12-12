# 真实升温场在普通大圆周上的 Lüscher 质量修正

固定[周期模型](period.md)的严格升温零场，沿**同一临界磁切线**取周期及全格极限。假定该切线欧氏不变。$m$ 为无限空间最低磁质量，$m_L$ 为 $z$ 方向周期 $L$、沿 $x$ 传播、总横动量为零的[真实屏蔽隙 (2)](screen.md)。本页以
$$
          \mathscr M(\nu)=-\mathfrak a(\nu)/Z^2
$$
表示相对论单粒子归一下的前向振幅，其中 $\mathfrak a$ 是[正交点 (2)](perpendicular.md)的负累积量截肢值。即 $s=2m^2+2m\nu,\ t_{\rm sc}=0,\ u_{\rm sc}=2m^2-2m\nu$。动量归一为 $\langle p'|p\rangle=2\omega_p(2\pi)^2\delta^2(p'-p)$，连通的 $S-1$ 取 $i(2\pi)^3\delta^3(P_{\rm out}-P_{\rm in})\mathscr M$，由[实波包 (2)–(4)](range.md)的常数换算。

**条件候选**。存在小 $p_0>0$ 及 $\delta>0$，使
$$
      \boxed{\qquad
        m_L-m
           =-\frac1{4m}\int_{|p|<p_0}
                   \frac{d^2p}{(2\pi)^2}\,
                       \frac{e^{-L\omega_p}}{\omega_p}
                            \mathscr M(i p_x)
                      +O(e^{-(m+\delta)L}).
                   \qquad}
 \tag{1}
$$
$\omega_p=\sqrt{m^2+p_x^2+p_y^2}$。可将 $p_0$ 换成任意更小的固定正数，调整 $\delta$。因此
$$
       \boxed{\qquad
         \lim_{L\to\infty} L e^{mL}(m_L-m)
                 =-\frac{\mathscr M(0)}{8\pi m}>0 .
                         \qquad}
 \tag{2}
$$
这不预设高能前向振幅在整条复直线上的解析域。速度严格更快的误差保证可以继续读取任意固定阶 $1/L$ 系数。未证明所有临界切线的 $\mathscr M(0)/m$ 相同。

## 由同一份窗系数比较斜率

先将[仿射式 (1)](affine.md)在两端都用同一枚 $f$ 窗。对 $y,z$ 作完整横向和时这两个方向上的平移全被吸收，剩余是将 $X$ 换成 $X+s_1-s_2$ 再对 $f$ 的两个 $x$ 位置积分。格距极限中该操作为普通积分。固定 $X/L$ 在正紧段时，窗偏移不改变仿射式的适用性，只须略扩大该段。因此
$$
     e^{mX}(F_\infty^f(X)-F_L^f(X))
         = c_L+M_m^2 a (m_L-m)X+O(e^{-(m+\delta_1)L}).
 \tag{3}
$$
$a=Z/(2m)$，$M_m$ 见[对角稿](diagonal.md)。$c_L$ 中也包括把 $s_1-s_2$ 乘回指数后留下的常数，无需将它读出。

同一左边现在使用[垂直迹 (1)](vertical.md)及[垂直对角双极点 (1)](residue.md)。先在垂直迹取例如 $N=1$ 及相应的 $\eta>0$，再选 $\theta>0$ 小至 $2m\theta<\eta/2$，用 $X=\theta L,2\theta L$。这时垂直迹的绝对误差在乘回 $e^{mX}$ 后仍有严格指数余量。双极点稿的横向误差在这两处同样有余量，因为 $X\ge\theta L$ 且外面已有 $e^{-L\omega_p}$。故
$$
       e^{mX}(F_\infty^f(X)-F_L^f(X))=
          c'_L+ X\frac1{W^2}\sum_{|p|\le p_*}e^{-L\omega_p}
                 \frac{M_m^2\mathfrak a(i p_x)}
                             {8m^2\omega_p Z}
                       +O(e^{-(m+\delta_2)L}).
 \tag{4}
$$
最后才在 (3) 中取所选 $\theta$ 的仿射式，允许其 $\delta_1$ 随 $\theta$ 很小。两处相减，除以 $\theta L M_m^2 a$，给出 (1) 的格点动量和版本。两个指数余量只须均严格为正。未将垂直迹在 $X\gg L$ 处的绝对误差当成相对误差。

## 离散横向和至积分

选边长 $2b$ 的固定小正方形，中心为原点，闭包在所用复解析小球的实内区，亦在 $|p|<p_*$。其外的格点和以及半径更小的圆盘以外的积分都可用 $e^{-(m+\delta_3)L}$ 控制。说明为何正方形内离散求和的误差可保持指数余量，即使 $W$ 只是 $L^3$ 阶。

将两对边移至距原位置 $O(1/W)$ 的相邻格动量中点。对任一坐标固定另一实变量，用
$$
                       \frac{W}{2}\cot\frac{W p_j}{2}
$$
作留数核，包住这一整列允许动量。矩形的上下边在 $\pm i\epsilon$，$\epsilon>0$ 小固定；在两竖边，$|\cot(Wp_j/2)|\le1$，整个被积振幅至多 $C e^{-(m+c_b)L}$，因 $\operatorname{Re}\omega_p$ 仍有固定余量。在上、下横边将余切各换为相应极限 $\mp i$，核误差除以 $W$ 后至多 $C e^{-\epsilon W}$，解析延拓代价至多 $e^{C L}$。将两条常数核横边移回实线，仍只损失竖边的严格余量。留数定理给 $W^{-1}$ 乘该列的和等于 $dp_j/(2\pi)$ 积分加上述误差。再作另一维，第一维的实积分在需要的小复带上仍全纯，且相同上盖一致。故得 (1)。

## 系数与符号

$\mathscr M$ 偶且在原点全纯。由极坐标及 $\omega d\omega=|p|\,d|p|$，
$$
        \int\frac{d^2p}{(2\pi)^2}
                     \frac{e^{-L\omega_p}}{\omega_p}
                         =\frac{e^{-mL}}{2\pi L}.
$$
二次及更高余项多付至少一次 $1/L$，而[正交点下盖 (3)](perpendicular.md)给 $\mathscr M(0)<0$，得 (2)。更一般地令
$$
          A(v)=\int_0^{2\pi}
           \mathscr M\big(i\sqrt{2mv+v^2}\cos\varphi\big)
                              \frac{d\varphi}{2\pi} .
$$
$A$ 在零点实解析，任意固定 $n\ge0$ 下
$$
        m_L-m=-\frac{e^{-mL}}{8\pi m}
              \sum_{j=0}^n\frac{A^{(j)}(0)}{L^{j+1}}
                    +O_n(e^{-mL}L^{-n-2}).
 \tag{5}
$$
特别 $A'(0)=-m\mathscr M''(0)/2$。$A^{(j)}(0)$ 对 $\mathscr M^{(2j)}(0)$ 的系数非零，故仅普通周期大 $L$ 的屏蔽质量函数就唯一决定这份前向振幅在 $\nu=0$ 的解析芽。

这一物理关系已有 Lüscher 展开背景。对三维 Ising，参见 José Matos，[Forward Scattering from Screening Masses in the 3D Ising Model，§4.2，(4.7)–(4.12)](https://arxiv.org/pdf/2612.00176#page=12)。该文以普通和扭转周期作数值研究。这里仅推普通周期，用真实格上双覆盖、横向转移和垂直谱迹控制余项；未把数值拟合或全局散射假设当作输入。两份最短绕向均在垂直迹与两枚交叉配对的精确计数中，(1) 对应质量而非质量平方，因而 (2) 的分母有 $8\pi$。
