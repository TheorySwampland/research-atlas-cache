# 正余谱恰为整未来锥非标准部分

Lacia，ising-max-06，2026-12-12 UTC。固定三维最近邻、单位耦合、精确临界、零场无限体积自由态的一枚实际切线 $X$ 及同一张增广网。采用[谱分解 (1)–(5)](spectrum.md)、[远尾模共轭 (1)](../pencil/arrival.md)、[截锥图极限 (3)](../pencil/mirror.md)、02 [伸缩坐标和有号质量轴 (5)](../../20261211-ising-c4-02-entropy/ray/speed.md)、07 [标准投影后的支撑 (3)](../../20261211-ising-c4-07-radial-comparison/nulljump/reverse.md)及各自所引候选前提，Git blob 依次为 `49cf5b85`、`82f1a83d`、`3124b485`、`95b6a9d5`、`a9f8923a`。本页不假设已有伸缩群，不作伸缩不变平均，亦不假定整锥标准。推导中只用 07 所引 (3) 的有号轴构造，在真实模群坐标上直接使用，未调用该稿的 Mellin 公式。

## 整锥中的坐标

写 $E$ 为未来整锥标准部分的投影。它约化平移与保向保时 Lorentz，因而可在内部空间使用并约化质量。在 $E$ 上令 $U_t$ 是真实模群，取生成元 $-\log\Delta_+/(2\pi)$。在内部正质量部分选 Lebesgue 坐标
$$
  E\mathcal K=L^2(\mathbb R_+,dm;\mathcal N),\quad
  (U_t\psi)(b,k,m)= e^t\psi(e^t b,e^t k,e^t m).
$$
整锥模共轭在这里为固定反酉对合 $C$，外部测度为 $db\,dk/b$，$2ab=m^2+k^2$。这是 02 所引伸缩坐标构造只在标准部分施行的版本。具体由该部分的 Borchers 关系提去外部 Weyl 变量，沿 $\log m$ 将余下的平移酉纤维变换平凡化。两种时空单位 $2ab$ 与 $4ab$ 只换去外变量的常数。内部 $\Lambda$ 不要求被 $E$ 约化。若 $E$ 无正质量部分，取 $\mathcal N=0$。

奇剪切列有
$$
       (EJ_w f)(m)=u(m) f(m),\qquad
       \|(1-E)J_w f\|^2=\int |f|^2dD_\perp,\qquad
       dD_X=\|u(m)\|^2dm+dD_\perp .                                 \tag{1}
$$
确实嵌入与 $E$ 都交织质量的有界函数，用紧质量窗上的常数一即可定义相容的 $u$。以下 $u$ 采用[远尾模共轭稿](../pencil/arrival.md)中 $J_w$ 的相位，楔反酉去外部反射后的 $C_W$ 满足 $C_W J_w f=-J_w\bar f$。

## 结论

将 $u$ 延到负轴，令 $u(-m)=-C u(m)$。它是上半面解析向量的边值，解析延拓按 Poisson 积分取。两动量的模共轭式成为
$$
  \boxed{\quad L(p,q)=\frac\pi2\langle u(ip),u(iq)\rangle ,
                            \qquad p,q>0 .\quad}                    \tag{2}
$$
$Cu(ip)=-u(ip)$，故内积为实。于是[谱分解 (1)](spectrum.md)可取 $b(z)=\sqrt{\pi/2}\,u(iz)$，实结构为 $-C$，$\tau$ 正是 $D_\perp$ 对称延拓后各半。特别
$$
  \boxed{\quad Q(p)=\int\frac{dD_\perp(m)}{p^2+m^2}
                 +\min_{C c=-c}\int_0^\infty
                          \frac{\|u(m)-c\|^2}{p^2+m^2}\,dm .
          \quad}                                                    \tag{3}
$$
极小点是 $u(ip)$。在 $E=0$ 时 (2) 为零，(3) 第一项读出全部剪切谱。$D_\perp$ 包括 $D_X$ 的所有奇异部分，仍可能有绝对连续部分。

[高频总量 (1)](front.md)中存在共同物理源的条件现在等价于
$$
    \mathscr B=D_\perp(0,\infty)+
       \inf_{C c=-c}\int_0^\infty\|u(m)-c\|^2dm<\infty .            \tag{4}
$$
低端 $Q(0+)$ 只需将两份测度各乘 $m^{-2}$。有限时分别有唯一的最优常向量，两端可以不同。必须是 (3) 整体为零，才可直接用[能量等号 (2)](../pencil/energy.md)判定此切线固定。尚未从真实模型取得。

## 有号质量轴给出的解析性

先核验支撑。对内部 $\Lambda\le R$ 的波 $v$，令
$$
        F_v(m)=(Ev)(m),\qquad
        F_v(-m)=-C(EC_W v)(m),\quad m>0 .
$$
取逆变换 $F^\vee(t)=(2\pi)^{-1/2}\int e^{-itm}F(m)\,dm$。有
$$
                       \operatorname{supp}F_v^\vee\subset[-R,\infty).
                                                                    \tag{5}
$$
这正是 07 有号轴 (3) 去掉统一的 $1/\sqrt2$。说明单纤维的用法。先取 $C_W v=v$，在楔波的 $b$ 侧用 $R^2-\Lambda^2\ge0$ 的正时间位移，继而送入截锥抵消 $\Lambda^2$，**此后**才将未来锥实波投到 $E$。标准部分的实向量由模群与模共轭决定，在固定速度 $b=cm,\ k=dm$ 下乘 $\sqrt m$ 后为上半面 Hardy 波，负轴镜射是 $-i C$。按 02 有号轴 (5) 证明去掉外窗并取 $c=1/(2R),d=0$，得到正半轴 $\sqrt m(Ev)(m)$、负半轴 $-i\sqrt m C(EC_Wv)(m)$，逆变换支在 $[-R,\infty)$。乘 $e^{-i\pi/4}(\delta-im)^{-1/2}$ 再送 $\delta\downarrow0$，正边系数一，负边系数负一。$C_W$ 保持长度，实虚分解给一般式。全部投影之后都在上述真实模群坐标中，故无额外几何相位。

对 $f\in C_c^\infty(0,\epsilon)$，$v=J_w[\int f(r)\sin(mr)dr]$ 支在 $\Lambda\le\epsilon$，由[正弦支撑 (1) 前](../../20261211-ising-c4-02-entropy/balance/zero.md)。代入 (5)，两岸恰为同一函数 $u(m)\int f(r)\sin(mr)dr$。以支于 $(0,\epsilon)$ 的非负光滑窗使 $\int r f(r)dr=1$，正弦因子逐点趋 $m$ 且绝对值不超过 $|m|$。由 $\int_{-R}^R\|u\|^2dm\le CR$，在温和分布中得到 $(m u)^\vee$ 支在 $[0,\infty)$。因而 $u^\vee$ 在负开轴恒定。将其与 $R^{-1}\varphi(t/R)$ 配对，取 $\varphi$ 负轴紧支、积分一。在质量侧按 $|m|\asymp 2^j/R$ 求和，该配对 $O(1/R)$，故常数为零。

这里给出边值的细节。$u(m)/(m+i)$ 属于 $L^2(dm)$，逆变换支在非负轴，后者可由乘子是正时间指数的变换，先作光滑紧支时间逼近得到。于是它是上半面 $H^2$ 边值。等价地，$u$ 在 $\zeta=(m-i)/(m+i)$ 的圆盘坐标有 $H^2$ 边值。直接检验即在圆周概率 $dm/(\pi(1+m^2))$ 下，$u$ 的每个负次系数为零，因它是 $u(m)/(m+i)$ 与有正时间支撑的真分式相乘的无共轭积分。两份 $L^2$ 的支撑在反号后至多交于一点。由圆盘级数展开得 $u$ 的 Poisson 积分就是全纯延拓。对称性给 $u(-\bar z)=-C u(z)$。

## 两波的归一

在远尾模共轭 (1) 中取 $s=q/p$。标准部分的第二槽波在 $U_{\log s}$ 作用后是
$$
       s^{-1/2}g_p(k)\chi(m/b)(m^2+p^2)^{-1/2}\,C u(sm).
$$
因而
$$
       L(p,q)=-p\Re\int_0^\infty
                          \frac{\langle u(m),C u(sm)\rangle}{m^2+p^2}\,dm .
$$
标量 $F(z)=\langle C u(z),u(sz)\rangle$ 全纯，两因子在圆盘中均为 $H^2$，乘积边值按 $L^1$ 强收敛。于是 $F(ip)$ 是全轴 Poisson 积分，且 $F(-m)=\overline{F(m)}$。上式恰为 $-\pi F(ip)/2$，由 $Cu(ip)=-u(ip)$ 得 (2)。由于实闭张成复化后包含整条解析向量，取最小实现也不改变边值范数。代入谱分解即得 (3)–(4)。

还可将 (3) 写成普通实 Hilbert 距离。令 $\psi_p=J_w[g_p(k)\chi(m/b)(m^2+p^2)^{-1/2}]$。在标准部分中令 $\psi_p[c]$ 将 $J_w$ 换成质量上常值标签 $c$。则
$$
       Q(p)=\min_{Cc=-c}\|\psi_p-\psi_p[c]\|^2,\qquad
               \sqrt p\,\psi_p[c]=U_{-\log p}\psi_1[c].
$$
这里不要求所比较的常值标签本身产生局域场，也没有把模群当作物理网的既有几何伸缩。
