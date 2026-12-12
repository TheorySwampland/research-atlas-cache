# 混合两楔的纵动量份额

Lacia，t16v，2026-12-12。采用[记录 (1)–(3)](record.md)、[移频 (1)–(5)](modulation.md)、[端点 (1)–(3)](edge.md)及其候选输入。此处直接在两枚物理算子分居左右楔的场合使用同一载频。结论对一枚固定的正总纵动量带给出纵动量份额之比的复角。补充的推进磨光见[推进与份额](share-boost.md)。

## 读数和结论

固定 $0<\gamma<1/2$，沿记录列取 $Z_i=\chi(b)f(Y)v_i$，$\chi\in C_c^\infty((b_0,b_1))$，$b_1>b_0>0$，$f$ 光滑紧支。$C,D$ 分别是严格右楔和严格左楔内平移光滑的有界局域元。允许随切线变化，紧支撑及每个固定阶导数范数有共同上盖。记沿 $v$ 的独立物理平移为 $C_t,D_y$，取
$$
        F_i(t,y)=\langle b Z_i,C_t D_y\Omega\rangle .
$$
用第二槽线性。以 $e^{i(\alpha t+\beta y)}$ 表示谱变量。$\beta\ge0$，总量 $B=\alpha+\beta\in[b_0,b_1]$。这里 $\alpha$ 可为负。以下只取 $\alpha,\beta>0$，先以权 $(\alpha\beta)^n$ 去掉端点，$n\ge6$ 固定。

令 $\mathcal F_i$ 表 $F_i$ 在该约定下的 Fourier 系数分布，即测试乘子 $m(\alpha,\beta)$ 的配对为将对应乘子施于 $F_i$ 后在 $(0,0)$ 的值。记
$$
  M_i(\xi,\eta)=
       \big\langle\mathcal F_i,\,
          \mathbf1_{\alpha,\beta>0}\,\alpha^{n+i\xi}\beta^{n-i\eta}
       \big\rangle .                                                \tag{1}
$$
这里与分布的配对取线性；可在两变量各加一个紧支光滑窗，在 $[0,b_1+1]$ 恒一。所得乘子的逆变换可积，故只用 $F_i$ 的有界性，定义不涉及粗指示乘任意分布。对 $\xi,\eta\ge0$ 有固定 $N$ 使
$$
  \boxed{\qquad
    \limsup_i |M_i(\xi,\eta)|
       \le C(1+\xi+\eta)^N
                 e^{-\pi(1-2\gamma)\min(\xi,\eta)} .
     \qquad}                                                       \tag{2}
$$
常数对 $\chi$ 在给定带的上确界一致，$C,D$ 只用固定有限阶半范数。对任意 $\xi,\eta$ 都有不带指数因子的多项式上盖。

因而令 $r=\log(\alpha/\beta)$，把加权的正份额分布沿此映射推到 $r$ 轴，其任一分布极限都在
$$
                     0<\Im r<\pi(1-2\gamma)                        \tag{3}
$$
有全纯延拓，取实轴分布边值。推前可以先对 $M_i(\xi,\xi)$ 作 Fourier 反演定义，等同于在测试窗中换元。事实上 $(1+|\xi|)^{-N}$ 乘其变换一致有界，固定紧频段上还可对 $\xi$ 求导，所加的对数由原点处固定次幂吸收。任一子列极限有 (2)，以 $e^{-i\xi r}$ 作反演核即可。正号的 $\Im r$ 来自 (1) 所用的 $e^{i\xi r}$。

## 正负半轴的代价

对第一变量取上半平面解析函数，第二变量取下半平面解析函数
$$
        m_\xi^+(z)=\frac{z^{n+i\xi}}{(z+i)^{2n}},\qquad
        m_\eta^-(z)=\frac{z^{n-i\eta}}{(z-i)^{2n}} .
$$
各取其所在半面的连续对数。两个边界乘子分别由支在 $[0,\infty)$ 和 $(-\infty,0]$ 的一次可积核给出，约定 $m(\lambda)=\int l(t)e^{it\lambda}dt$。支撑以闭合无极点的半圆直接得到。把每个边界乘子分别限到正频、负频，记为 $m_{\cdot,>},m_{\cdot,<}$。每个正频部分及除以 $i\lambda$ 后的逆核一次范数至多为固定多项式 $C(1+|\xi|+|\eta|)^N$。两个负频部分依次多得 $e^{-\pi\xi}$ 和 $e^{-\pi\eta}$。这些断言可由乘子及一阶导数的二次范数上盖再用 Cauchy 得到。负半轴的模因子分别是 $|e^{i\pi(n+i\xi)}|$ 和 $|e^{-i\pi(n-i\eta)}|$。

以 $(\alpha+i)^{2n},(\beta-i)^{2n}$ 的对应微分多项式替换 $C,D$，仍记作 $C,D$。此后先应用两枚完整的半面乘子。由核支撑，双楔恒等式只用在 $t\ge0,\ y\le0$，那里仍有原来的左右楔余量。恢复 (1) 时只须删掉负频部分，因微分多项式正好取消分母。$\beta<0$ 本来就为零，$\alpha<0$ 的费用至多是上述多项式乘 $e^{-\pi\xi}$。$F_i$ 在全平面各阶上盖由统一负图与测试平移光滑性给出。

## 单载波的选择

在 $Q\le q\le2Q$ 作归一化平均，$Z_{i,q}=e^{iqY} Z_i$。用
$$
       U_{i,q}=\langle Z_{i,q},C_t H_q D_y\Omega\rangle,\qquad
       V_{i,q}=\langle Z_{i,q},D_y H_q C_t\Omega\rangle .
$$
在两枚完整乘子的核支撑内，$F_i=U_{i,q}+V_{i,q}+O(Q^2 h_i^{2-\gamma})$。在全实平面有
$$
 \begin{aligned}
      \|U_{i,q}\|_\infty+\|V_{i,q}\|_\infty&\le C Q^\gamma,\\
  \|P_{t,+}\partial_t[U_{i,q}]_Q\|_\infty+
  \|P_{y,+}\partial_y[V_{i,q}]_Q\|_\infty&\le C Q^{\gamma-1/2}.
 \end{aligned}                                                       \tag{4}
$$
第二条为端点稿，两个外算子均在 $u=0$ 单侧，内侧仅用平移图。第一条可在[移频稿 (2)–(3)](modulation.md#不把-a-截断穿过移频)的分段中不作探测器估计，直接用算子范数，且 $b$ 已在固定正紧带。具体将内侧的 $a$ 截成 $A=Q^2,2Q^2,\ldots$ 各档，内波代价 $C Q/\sqrt A$，源端截 $M\le4\sqrt{A b_1}$ 花 $C A^{\gamma/2}$。其余质量档仍用外侧平移分部，任意次逆幂可和。因此无需在 (4) 首行增加任意小正指数。

对 $U$ 用整枚 $m_\eta^-$，对 $m_\xi^+$ 分正负两段。正段先在 $U$ 的外算子作正频一次导数，再用除去该导数的正段逆核。负段用粗界及 $e^{-\pi\xi}$。对 $V$ 正好反过来。先令 $i\to\infty$，得到 (1) 的上极限至多为固定多项式乘
$$
        e^{-\pi\xi}
           +Q^\gamma(e^{-\pi\xi}+e^{-\pi\eta})+Q^{\gamma-1/2}.
$$
取 $Q=\max(2,e^{2\pi\min(\xi,\eta)})$ 即 (2)。固定总带外未作 $\chi\to1$ 的无界极限，(3) 也没有给反向整条角域。
