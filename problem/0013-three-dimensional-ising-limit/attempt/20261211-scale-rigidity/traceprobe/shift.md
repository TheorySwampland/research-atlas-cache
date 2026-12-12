# 能量平移后在质量壳的两端取值

固定题定真实切线、增广网，沿用 02 [全角 Hankel (3)][angle]、[切口移线 (3)–(5)][slit]，t16v [四支反向 (1)–(3)][return]、[Stieltjes 切口 (1)–(3)][stieltjes]，本端[光锥边界 (1)](../sphere/indicator.md)与[整乘子 (3)](../sphere/velocity.md)及各自候选前提。$\Pi_\sigma$ 为单磁投影。**只取已经在单磁空间中的共同有限谱波**，不假设 $\Pi_\sigma$ 保共同谱。这里也不要求二点幂或质量密度。

## 两端式

设 $v\in\mathcal H_\sigma\cap\mathcal B_\lambda$ 的普通空间角为零，$b=2\sqrt\lambda$，$F(m,E)$ 为其逐质量能量整振幅。写 $D(m)=\|F(m,\cdot)\|_{L^2(m,\infty)}$。按[全角稿][angle]，对 $q\in\mathbb C$ 有
$$
         |F(m,m+q)|\le \sqrt\lambda\,D(m)
                                  e^{b|\Im\sqrt q|}.                \tag{1}
$$
取任意复常数 $u$，置 $h_\pm(m)=F(m,\pm m+u)$。取
$$
     f(q)=q^{-i\xi}
            \exp\big(-d\sqrt q-c q^{1/4}-c' q^{-1/4}\big),
        \quad d>\sqrt2\, b,\quad c,c'>0,\quad \xi\in\mathbb R ,
$$
在去负实轴上取主支，$f_\sigma(m)=f(-m+i\sigma0)$，$\sigma=\pm1$。$U(r),V(r)$ 为[第二支稿](szego.md)的普通角零两份实边，其中 $V$ 的定义包含 $2m<r^2$ 的截断。存在绝对有限常数 $C_*$ 使
$$
    \boxed{\quad
      \operatorname{supp}\mathcal F_{r\to p}
         \big[ U(r)(f h_-)+V(r)(f_{\operatorname{sgn}r}h_+)\big]
                    \subset (-\infty,C_* b] .
      \quad}                                                        \tag{2}
$$
两项的括号内均在 $L^2(d\nu)$，$d\nu=2\pi d\rho_X$。第一项允许增长的 $h_-$，由正轴上的 $e^{-d\sqrt m}$ 支付。第二项读取原波在 $E=m+u$ 的值。门槛不依赖 $u$ 及所取的切口函数。此处先在移动谱带里作单磁检验，没有把真实质量的锐截当作保持真长度的操作。

## 平移不消耗共同谱

任意 $\eta\in\mathbb C$，以 $F(m,E+\eta)$ 作振幅仍得 $\mathcal H_\sigma\cap\mathcal B_\lambda$ 中的普通角零向量，且为 $\eta$ 的整向量。证明只需一根轴。用 $\gamma=(E-p_1)/2>0$、横动量 $k=p_2$ 的适配表示，在固定 $\gamma$ 上把波写成
$$
       V(k)=J\left[F\left(m,\gamma+
                                  \frac{k^2+m^2}{4\gamma}\right)\right] .
$$
$V$ 是偶二次函数，其横 Fourier 谱满足 $\gamma(Y^2+\Lambda^2)\le\lambda$。取
$$
              \mathcal D V=\frac{2\gamma}k\,V'(k)
                            =2\gamma\int_0^1 V''(t k)\,dt .
$$
积分在横二次范数中收敛，因为 $V''$ 的范数至多 $(\lambda/\gamma)\|V\|$ 且伸缩代价 $t^{-1/2}$ 可积。每个 $0<t\le1$ 的伸缩只把 $Y$ 向内缩，保留同一联合谱上端，故 $\mathcal D$ 在该偶带中有界，范数至多 $4\lambda$。它正对应原振幅的 $\partial_E$，可先固定质量用整性核验，再由横向弱微分和有界积分识别。对 $\gamma$ 积分，普通角零使同一结论适用所有轴，因旋转搬运与能量微分相容。反向一根也由空间转动给出。于是 $e^{\eta\mathcal D}$ 给所称平移，绝对收敛的 Taylor 和可在物理实壳逐质量识别。这里用实际 $Q$ 的联合谱条件而非只用 (1)，未交换 $J$ 与 $\Lambda$。

## 固定平移的切口

对任意固定 $\eta$，先有
$$
 \begin{split}
   \operatorname{supp}\mathcal F_{r\to p}\Big[
       &U(r)\big(f(m)F(m,r^2+m+\eta)\big)\\
       &+V(r)\big(f_{\operatorname{sgn}r}(m)
                                  F(m,r^2-m+\eta)\big)\Big]
                                      \subset(-\infty,b] .           \tag{3}
 \end{split}
$$
$V$ 项只取 $r^2\ge2m$，故两份能量平移前都在实壳。$f$ 还可乘在割平面有界、两岸光滑且各阶导数在两端至多幂增的全纯函数。

说明如何复用 02 [切口稿 (4)–(5)][slit]。把该稿普通角零的 $v_A=A(\sqrt E)\Phi$ 改成 $A(\sqrt E)F(m,E+\eta)$，仍是辅助径向 Schwartz 空间到物理二次空间的连续映射。若 $A$ 的辅助 Fourier 半径为 $p_0$，则乘子对 $E$ 整且在负能量上的增长上端不超过 $p_0\sqrt E$，由二维 Fourier 反演在纯虚轴上取值即可。由[整乘子](../sphere/velocity.md)的真图换元与[光锥边界](../sphere/indicator.md)，该向量的 $2\sqrt P$ 上谱至多 $b+p_0$。此处用反向波中两因子的绝对值上盖即可，不要求指示函数相加取等。

因此沿该稿把 $A_z(\xi)=f(\xi\cdot\xi-z^2)$ 在辅助 Fourier 端分壳，在 $z=x-iy$ 的对角延拓时只多付 $e^{by}$。该稿的移线到恰为 $y$ 的虚高仍合法，因为新增的 $e^{-d\sqrt q}$ 模至多一，导数的端点代价由原平坦因子吸收。固定 $\eta$ 后，两实参数的显式边值和一次测试参数导数只有幂增长，按 (1) 在 $E\ge m$ 上取 $\eta$ 平移即可。于是同一对角迹论证和除去下半面平方根的步骤给 (3)。$E$ 平移在固定复紧集上全部有界，故 (3) 允许对 $\eta$ 微分。

## 用有界的变动平移消去 $r^2$

令 $L>1$，取
$$
     Z_L(r)=\frac{r^2}{(1+i r/L)^2},\qquad
     g_L(q)=-\frac{2q}{(1+\sqrt q/L)^2} .
$$
前者在下半面有界全纯，后者在割平面有界全纯，满足 (3) 对附加因子的要求。将 (3) 的两份振幅分别改成
$$
 \begin{aligned}
          &F(m,r^2+m+u-Z_L(r)+g_L(m)),\\
          &F(m,r^2-m+u-Z_L(r)+g_L(-m+i0\operatorname{sgn}r)).
 \end{aligned}                                                       \tag{4}
$$
合并后的支撑上端仍至多 $b$。确实对平移参数按两份增量 Taylor 展开，在每个有限项用 (3) 的导数，把 $g_L$ 的幂放入切口函数，$Z_L$ 的幂是下半面乘子，不增上端。对每个固定 $L$，两份增量在实边有共同有限上界，(1) 给平移参数在任意固定圆盘上的一致范数支配。故可用 Cauchy 绝对和在有界实边函数的范数内求和。

当 $L\to\infty$，(4) 点态趋 $h_-,h_+$。需防止在 $|r|\asymp L$ 付指数大代价。写
$$
           d_L(t)=L\min\{(|t|/L)^{3/2},1\}.
$$
有共同绝对常数 $C$，使第一份的 (1) 指数内 $|\Im\sqrt{E-m}|$ 至多
$\sqrt{|u|}+\sqrt{2m}+C d_L(r)$，第二份在 $r^2\ge2m$ 时至多 $\sqrt{|u|}+C d_L(r)$。事实上 $|r|\le L$ 时
$$
         |r^2-Z_L(r)|\le C|r|^3/L,\qquad
     |g_L(-m+i0\operatorname{sgn}r)-2m|
                       \le C m^{3/2}/L \quad(2m\le r^2).
$$
且 $|g_L(m)|\le2m$。当 $|r|>L$ 时，从原来非负的 $E-m$ 移去模至多 $3L^2+|u|$ 的量，虚平方根上盖由此得到。

取下半面有界乘子
$$
        B_L(z)=\exp\left[
           -\frac{i C b}{\pi}
            \int_{\mathbb R}d_L(t)
                      \left(\frac1{t-z}-\frac{t}{1+t^2}\right)dt
                    \right] ,
$$
其中 $C$ 至少为上段的共同常数。实边模为 $e^{-Cb d_L(r)}$，故乘后 (4) 两槽连同各自的 $f$ 在实轴统一有界。因 $d_L$ 偶，$B_L(r)$ 逐固定实点趋向 $e^{-6i C b r/\pi}$。具体令 $d_1(t)=\min(|t|^{3/2},1)$，配对正负半轴后主值积分为
$$
           2r\,\operatorname{pv}\int_0^\infty
                          \frac{d_1(t)}{t^2-(r/L)^2}\,dt .
$$
在 $t>2|r|/L$ 用支配收敛，在较小段以 $|r|/L$ 换元得 $O((|r|/L)^{1/2})$，取定的无量纲主值有限。$2\int_0^\infty d_1(t)t^{-2}dt=6$，虚部的边界项亦趋零。

乘下半面有界函数不增加实边 Fourier 上端，这里可先将原函数乘 $e^{-ibr}$，再用有界 Hardy 边值的乘法。送 $L\to\infty$ 后按支配收敛取分布极限，最后撤掉所剩线性相位，给 (2)，$C_*=1+6C/\pi$。全部步骤只对两支合并后的 Fourier 上端进行，不要求两支分别有上端。

[angle]: ../../20261211-ising-c4-02-entropy/front/hankel.md
[slit]: ../../20261211-ising-c4-02-entropy/border/slit.md
[return]: ../../20261211-tangent-uniqueness/shell/arrival/return.md
[stieltjes]: ../../20261211-tangent-uniqueness/shell/arrival/stieltjes.md
