# 用一个普通或反周期屏蔽模读取前向振幅

实际模型仍为严格升温、零外场，同一原磁切线满足欧氏性，沿用[普通周期 (1)–(5)](luscher.md)及[反周期仿射式 (1)](signed-wrap.md)的前提。取
$$
        k=j\pi/L,\qquad \eta=(-1)^j,\qquad
       \Omega_k=\sqrt{m^2+k^2},\qquad
       D_{\eta,L}(k)=m_{\eta,L,k}^2-m^2-k^2 .
$$
偶 $j$ 用普通周期，奇 $j$ 用反周期。$j$ 不必固定。$\mathscr M(\nu)$ 的约定同[正交前向截肢](luscher.md)。存在 $k_0,p_0,\delta>0$，当 $L$ 足够大时，对所有 $|k|\le k_0$ 的允许动量一致有
$$
       \boxed{\quad
          D_{\eta,L}(k)=-\frac{\eta}{2}
             \int_{|p|<p_0}
                    \frac{e^{-L\omega_p}}{\omega_p}
           \mathscr M\!\left(i\frac{\Omega_k p_x+k\omega_p}{m}\right)
                        \frac{d^2p}{(2\pi)^2}
                        +O(e^{-(m+\delta)L}) .
                    \quad}
 \tag{1}
$$
特别地，允许 $k$ 随 $L$ 变化并收敛到 $k_*\in[-k_0,k_0]$，有
$$
       \boxed{\qquad
         \eta L e^{mL}D_{\eta,L}(k)
                          \longrightarrow -\frac{\mathscr M(i k_*)}{4\pi} .
                \qquad}
 \tag{2}
$$
缩小 $k_0$，右端处处严格正。故两边平方隙修正的主符号相反。取最小两个模式的组合，还得到
$$
       \boxed{\qquad
         \lim_{L\to\infty} L^3 e^{mL}
               \big[D_{+,L}(0)+D_{-,L}(\pi/L)\big]
                               =-\frac{\pi}{8}\mathscr M''(0).
                \qquad}
 \tag{3}
$$
这些候选是同一模型的实际低谱结论，未使用跨临界切线普适性假设。

## 短周期转移插入一次翻号

用[垂直单粒子迹](vertical.md)的同一正周期横截面 $W,W$。沿 $z$ 传播时，若为反周期，在闭迹中插入全层翻号 $\mathcal F$，它与 $P$ 对易。取两窗中心 $0,t$，$|t|\le L/2$，选择负缝在长的另一弧上；窗按提升给值，因此换缝时不会改变读数。式中 $t$ 表时间差，温度已固定。记 $\eta=1$ 时插入恒等，$\eta=-1$ 时插入 $\mathcal F$。

* 分母的真空不变，所有低带为奇，单粒子和乘 $\eta$。余项用原迹绝对上盖，分母在大 $L$ 仍与一可比。
* [短间隔分解 (4)](vertical.md#短时间差的迹)时，连通对角和以及两个交叉项均乘 $\eta$，仍只减一次与分母匹配的真空项。较大间隔时，长弧是真空的收缩不变，短弧是真空的收缩因单窗作用在真空后为奇，乘 $\eta$。两弧都激发的尾估计仍只用普通柱的奇偶谱。故该稿 (5) 的两份非平凡周期像及连通对角和都乘 $\eta$。
* 对 $t$ 积分时再乘 $e^{ikt}$。因为 $e^{ikL}=\eta$，两份交叉项的符号恰好被平移的相位吸收，三段仍铺成全格的对应 Fourier 模。负 $t$ 取[原对角稿 (1)](diagonal.md)的同时平移及交换约定。误差上盖对所有实 $k$ 不变。

所以记两窗平滑的横和为 $F_{\eta,L,k}^f$，则
$$
          F_{\eta,L,k}^f(X)-F_{\infty,k}^f(X)
            =\frac{\eta}{W^2}\sum_{|p|\le p_0}
                           e^{-L\omega_p}D_{p,k}(X)
                            +O(e^{-(m+\delta_0)L}),\qquad
          D_{p,k}(X)=\int e^{ikt}H_p(t,(X,y))\,dt\,dy .
 \tag{4}
$$
先在 $|X|\le L$ 使用，且 $p_0$ 取固定充分小。允许格上将窗与负缝相交部分按提升延拓。换到连续模型由[反周期同列识别](signed-circle.md)。

## 水平极点的移动

[取两外极点 (2)](residue.md)的证明只多出 $e^{ikt}$，相应 $Q_w$ 换成 $(ik,w,0)$。横向分母 $m^2-Q_w^2=\Omega_k^2-w^2$。正交点的开管对 $k$ 小仍有统一余量，于是[路径移动 (3)–(4)](residue.md)给
$$
  D_{p,k}(X)=e^{-\Omega_k X}
     \left[-\frac{M_m^2\,\mathfrak a(i(\Omega_k p_x+k\omega_p)/m)}
                      {8\Omega_k^2\omega_p Z} X+c(p,k)\right]
                          +O(e^{-(\Omega_k+\delta_1)X}) .
 \tag{5}
$$
这里 $\Omega_k,m$ 在小区间内可比，$\delta_1>0$ 统一，$c(p,k)$ 在原点附近全纯。$Q_{\Omega_k}^2=m^2$，故窗因子仍为 $M_m$。两份方向 $\pm k$ 的积分相同，因 $p_x$ 可换号且 $\mathfrak a$ 偶。

## 为什么可以让模数随圆周增大

核实[反周期屏蔽根](signed-rank.md#屏蔽根的识别)及[小比例仿射式](signed-wrap.md)的统一性。以下各次只缩小 $k_0$，不改变已定的 $L$ 比例。

1. [反周期秩 (1)](signed-rank.md)及普通柱的秩对全部动量成立。取 $k_0$ 使 $\Omega_k$ 严格处于共同低带的内部。全格的最低原子为 $Z/(2\Omega_k)$，余谱有共同隙。局部比较和尾和只使用相位的模，故两个大步比值对该段给同一首项、共同正隙、指数小误差。对每个固定 $L$，只有有限枚允许格模，先取格距极限。
2. 在 (4) 的绝对误差已确定后，先取 $\theta>0$ 使 $4m\theta<\delta_0/2$，以后只需在 $X=\theta L,2\theta L$ 匹配斜率。仿射证明可用 $X\ge\theta L/2$ 并取 $N$ 足够大，使大间隔的共同余谱相对误差小于 $e^{-3mL}$。确定[条带计价 (4)–(8)](affine.md)的 $d,w,p$（最后一项是 Hölder 指数），所有柱根可取在固定正紧段，能隙已统一。由此也定出[奇绕局域化 (1)](narrow.md)的 $\delta_w>0$。
3. 余下区别是 $e^{-m X}$ 与 $e^{-\Omega_k X}$ 的比至多 $e^{N(\Omega_k-m)L}$。固定 $\epsilon>0$ 小于 $m/10$ 及 $\delta_w/10$，再使 $N(\Omega_k-m)<\epsilon$。于是[双覆盖估计 (3)–(5)](signed-wrap.md)给
   $$
          |m_{\eta,L,k}-\Omega_k|+
            |a_{\eta,L,k}-a_k|\le C L^C e^{-(m-\epsilon)L}.
   $$
   $2L$ 覆盖的全格替换仍给 $C L^C e^{-(2m-\epsilon)L}$ 的相对误差，坏绕圈仍严格超过 $m$。仿射证明中所有已除掉实际传播根的带估计不再损失 $e^{\epsilon L}$，因为真实根与 $\Omega_k$ 的差已经指数小。把 $e^{\mu X}$ 换成 $e^{\Omega_k X}$ 时，前一阶项粗上盖为 $C L^C e^{-(m-\epsilon)L}$，相乘的误差及最终大间隔的 Taylor 二阶余项都只花 $C L^C e^{-2(m-\epsilon)L}$。故[仿射式 (1)](signed-wrap.md)仍有一致的严格余量。
4. 两端涂抹后，$x$ 方向的指数使 $f$ 取实 Laplace 权 $\pm\Omega_k$，同时 $z$ 方向取 $\pm ik$。两腿都在壳上，故[普通周期斜率 (3)](luscher.md)改成 $M_m^2 a_k(m_{\eta,L,k}-\Omega_k)$。用 (4)–(5) 在两个指定 $X$ 作差，除以相同的窗权，得到
   $$
      m_{\eta,L,k}-\Omega_k
          =-\frac{\eta}{4\Omega_k W^2}
             \sum_{|p|\le p_0}\frac{e^{-L\omega_p}}{\omega_p}
                   \mathscr M\!\left(i\frac{\Omega_k p_x+k\omega_p}{m}\right)
                      +O(e^{-(m+\delta_2)L}).
   $$
   [格动量和至积分](luscher.md#离散横向和至积分)的共同解析邻域可保持，取平方差得到 (1)。

## 首项和偶次导数

用 $\int e^{-L\omega_p}\,d^2p/((2\pi)^2\omega_p)=e^{-mL}/(2\pi L)$，主贡献在 $\omega_p\downarrow m$，故得 (2)。再看两份积分振幅之差，先对 $p_x$ 正负平均。所得函数关于 $k$ 偶，$k^2$ 的 Taylor 系数在 $p=0$ 为 $-\mathscr M''(0)/2$。故代 $k=\pi/L$，用同一积分首项及两个符号相反，得 (3)。若 $\mathscr M''(0)=0$，(3) 仍成立，并未由最低阶严格正号推断二阶导数。

普通和反周期两种质量平方修正的物理关系可对照 José Matos，[§4.2 的最短绕行式 (4.10)–(4.11)](https://arxiv.org/pdf/2612.00176#page=12)及[§4.2.1 的矩展开](https://arxiv.org/pdf/2612.00176#page=13)。此处不作截断拟合，(2) 也可以只沿固定一种边界、以允许动量逼近一段虚交叉变量读出。未声称任意大动量的同一估计或扭转圆周上有连续的 $z$ 方向转动。
