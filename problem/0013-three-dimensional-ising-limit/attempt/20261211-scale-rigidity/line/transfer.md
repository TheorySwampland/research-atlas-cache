# 真实磁面上的点源收缩半群

使用[线源整函数 (1)](entire.md)、[轴磁化率扣除 (1)](energy.md)、t13s [真面分隔][sharp]与[时间传递][plane]的候选输入。取一条实际磁切线 $X$，记 $\pi$ 为水平磁面迹 $\xi$ 的律，$\mathcal H=L^2(\pi)$，$\Omega=1$。时间轴垂直于这张面。下文构造只用一条**固定空间点**的时间线，不需要给 $\xi$ 在这个点定义取值。

## 结论

对每个空间点 $x\in\mathbb R^2$ 和实数 $b$，在同一 $\mathcal H$ 上有强连续、自伴、保持非负的收缩半群 $S_{x,b}(t)$，$t\ge0$，有
$$
              S_{x,b}(t)=e^{-t H_{x,b}},\quad H_{x,b}\ge0,\qquad
              S_{x,0}(t)=P_t .                                    \tag{1}
$$
$P_t$ 是原来从一张真面到另一张的 Markov 半群。若 $t_j>0$、$t_1+\cdots+t_m=T$，$h$ 是同一条线上连续拼起、在第 $j$ 段取值 $b_j$、其它位置为零的函数，则
$$
       \boxed{\quad
          \langle\Omega,S_{x,b_1}(t_1)\cdots S_{x,b_m}(t_m)\Omega\rangle
                          = e^{-I_X(h)} .\quad}                    \tag{2}
$$
特别是拼接不需要额外端点定标。$S$ 亦即直接读原格点源的弱矩阵元极限，用同一原格轴磁化率作扣除。本文没有断言 $H_{x,b}=H-b\xi(x)$ 在任何共同算子域上有意义。

## 在真实面上构造向量

对紧支分片常数 $h$ 记
$$
     \mathscr D(h)=\tfrac14\iint (h(u)-h(v))^2 K_X(|u-v|)\,du\,dv .
$$
先取 $h=b{\bf1}_{(0,t)}$。用非负光滑概率窗 $\rho_\delta$ 只在横向作磨光，记 $\mu_\delta(du\,dy)=h(u)\,du\,\rho_\delta(y-x)d^2y$。令
$$
       W_\delta(h)=
          \exp\left(X(\mu_\delta)-\tfrac12 E X(\mu_\delta)^2
                                          -\mathscr D(h)\right).
$$
$\mu_\delta$ 固定时以有界体密度逼近。对 $G$ 取面三角多项式，即有限个实磁窗指数 $e^{i\xi(g)}$ 的复线性组合，$G_t$ 表示平移到时间 $t$。设
$$
        U_\delta=E[W_\delta(h)G_t\mid\xi] .
$$
有 $U_\delta$ 在**同一份面律的强二次范数**下收敛，定义其极限为 $S_{x,b}(t)G$。

证明时考虑任意两枚 $\delta,\eta$，用真面分隔和反射取
$$
      \langle U_\eta,U_\delta\rangle
       =E[\overline{G_{-t}} W_\eta(\theta h) W_\delta(h)G_t],
           \qquad(\theta h)(u)=h(-u).
$$
这里 $b$ 实，$\theta h$ 的密度位在下半空间。按指数单项展开，对每项用[整函数 (1)](entire.md)。所有线源密度的总变差满足统一一维小球上盖，面窗有二维上盖。故整份指数的方差扣除后有共同极限。剩下的二阶项逐项处理。

* 两份线源各自的自配对已扣去。跨端项趋于 $\int_0^t\int_0^t b^2 K_X(u+v)\,du\,dv$，由 $K_X(r)\lesssim r^{-2\beta}$ 于短距及 $2\beta<2$。两个时间变量至公共端点的距离之和给出不依赖横向宽度的上盖。
* 面与面、面与线的全部两点项都有极限。先对面密度积分，半径 $\epsilon$ 内的上盖为 $C\epsilon^{2-2\beta}$，包括线的端点位在测试面上时。
* $\mathscr D$ 有限，按[线能量稿](energy.md)的跳跃点积分即可。

故上述内积在 $\eta,\delta\downarrow0$ 时有共同极限，包含 $\eta=\delta$ 的情形。展开差的范数平方得 Cauchy 性。端点面窗按 $\mathcal H$ 中三角多项式先行定义，后面用算子收缩延拓。

## 收缩来自原格

在题定的无限格上记 $\pi_{\rm lat}$ 为一个整层的边际，$P$ 为一步条件期望，固定一个轴站 $o$。由分隔性和反射，$P$ 自伴且保持非负。在 $L^2(\pi_{\rm lat})$ 上令
$$
            T_\gamma=e^{-\chi_{\rm ax}\gamma^2/2}
                      e^{\gamma\sigma_o/2}\,P\,e^{\gamma\sigma_o/2}.
$$
这里指数是乘法。对任意整数 $N\ge1$，$\langle1,T_\gamma^N1\rangle\le1$。确实内部 $N-1$ 站剂量为 $\gamma$，两端各 $\gamma/2$，沿此表从零积分二阶导数，DSS 和 FKG 将对数矩母函数上盖为 $\tfrac12\chi_{\rm ax}\sum_j b_j^2\le N\chi_{\rm ax}\gamma^2/2$。对任意有界层函数 $F$，保持非负给
$$
             \|T_\gamma^N F\|^2
                   \le \|F\|_\infty^2\langle1,T_\gamma^{2N}1\rangle
                   \le\|F\|_\infty^2 .
$$
由谱定理及有界函数稠密性，$\|T_\gamma\|\le1$。这里无需格半群的对数生成元。

令 $\gamma=b u_s/s$，取 $N/s\to t$，中心为格面上最靠近 $s x$ 的站。在 $\langle F,T_\gamma^NG\rangle$ 用固定面三角多项式的原格版本。收敛可用上一节所有二阶项的格版，另有轴内二阶自项与扣除的差趋于 $-\mathscr D(h)$，由[轴能量 (1)](energy.md)。端点半权改全权在指数内的变动至多 $O(|\gamma|)=o(1)$，扣除的常数变动至多 $O(\gamma^2)$；实权归一的总期望有一致上盖，带有界测试时同样成立。线端接触点落在同一格胞时的线面配对仍由 $2\beta<2$ 控制。高阶部分用[整函数 (1)](entire.md)，包括复指数面窗。故极限恰为 $\langle F,S_{x,b}(t)G\rangle$。两面各自的二次范数也收敛，得算子收缩，并由稠密性延至 $\mathcal H$。保持非负也可在连续侧对非负有界面读数作逼近，取三角多项式的模平方逼近，使用其在 $L^4(\pi)$ 中的稠密性。时间反射给自伴性。

## 拼接

设 $h_1,h_2$ 在相邻不交的时间段上。跨端项为
$$
             C_{12}=\iint h_1(u)h_2(v)K_X(|u-v|)\,du\,dv,\qquad
             \mathscr D(h_1+h_2)=
                     \mathscr D(h_1)+\mathscr D(h_2)-C_{12}.       \tag{3}
$$
这是用零延拓展开平方，$C_{12}$ 绝对收敛。两份 $W$ 相乘后，若拿掉总指数的二阶项，余下指数中出现的 $+C_{12}$ 恰与 (3) 匹配。

对两段，用中间真面作条件分隔，将两端分别给定该面后取内积。两边均能用前述强二次收敛，所以在极限可以直接相乘。上段计算表明，所得矩阵元等于一个分片时间函数的共同磨光极限。更一般地，对任一有限分片 $h$，用同一个 $\mathscr D(h)$ 作上述向量构造。二次收敛证明逐字保持，格上改用逐段 $T_{\gamma_j}^{N_j}$，交界站的半权差仍只有有限项。因此得到的收缩恰按相邻分片相乘。取 $F=G=1$ 得 (2)，相同 $b$ 的两相邻段给半群律。此处不能单用两段格算子的弱极限相乘。

最后 $t\downarrow0$ 时，$\mathscr D(b{\bf1}_{(0,t)})\to0$，因为近端积至多 $C_b t^{2-2\beta}$，远端尾由 $\alpha>1/2$。线质量趋零，统一一维小球上盖仍成立，故高阶项及混合线面项都趋于无源的情形，端点两面在二阶上连续贴合。固定三角多项式矩阵元趋于恒等，由收缩性推得强连续。谱定理给 (1)。

## 首项与方向

上式直接给 $t\mapsto e^{-I_X(b{\bf1}_{(0,t)})}$ 为一份概率的 Laplace 变换。此结论只沿给定切线成立。若取 $X'=c X(\lambda\,\cdot)$，则按迹换元的自然等距同构，$S^{X'}_{x,b}(t)$ 对应于 $S^X_{\lambda x,cb/\lambda}(\lambda t)$，由 (3) 和各阶线积分的变量替换即可。尚未比较同一切线重新定标后这两份点源半群是否匹配。

[sharp]: ../../20261211-tangent-uniqueness/fk/sharp.md
[plane]: ../../20261211-tangent-uniqueness/fk/single.md
