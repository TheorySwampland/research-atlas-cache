# 复热时内的三份应力位置尾

Lacia。取题定模型任一实际磁切线，沿用 02 [反楔通量 (2)–(5)][flight]、[实点转动 (1)–(3)][real]、08 [适配标架][frame]及各自的候选前提。将实点转动中的**两点分别延拓**，再在共轭对角利用正性。无需预设伸缩不变测度。

## 结论

令 $2ab=M^2+k^2$，动量相位 $au+bv-ky$。内部测度为 $\mu$，$E_R=\mu(\mathbf1_{|x|\ge R})^{1/2}$。置
$$
   V_{j,z}=J_j[M^{d_j}e^{-zM^2}],\quad
   (d_t,d_\ell,d_w)=(2,2,1),\qquad \Re z>0 .
$$
这里 $t,w$ 为两剪切行，$\ell$ 为逆质量迹。存在共同的 $0<\delta<\pi/4$，对 $j=t,\ell,w$、$R>0$ 及 $|\arg z|\le\delta$，
$$
 \boxed{\quad
    \| E_R\partial_z^k V_{j,z}\|
      \le C^{k+1} k!\, |z|^{-k}
              \min\big(|z|^{-d_j/2-1/4},
                         R^{-3/2}|z|^{(1-d_j)/2}\big),
                         \qquad k=0,1,2,\ldots .
 \quad}                                                             \tag{1}
$$
$C,\delta$ 与切线无关。第一项只需 $\rho_{i,X}([0,u])\le C u$。第二项对 $\ell$ 在实轴上由 02 的时间积分式向逐点及复扇区推进。

## 可取实导数的点

用 $n=\partial_v,\ e=\partial_y$。取三种实局域场
$$
 \begin{aligned}
     B_\ell&=-\Theta,\\
     B_t&=(-\Box)T_{nn}-\partial_v^2\Theta/2,\\
     B_w&=\partial_v T_{ne}-\partial_y T_{nn}.
 \end{aligned}
$$
在 $b$ 适配标架，三份真空腿依次为
$$
          M^2 J_\ell 1,\quad b^2 M^2 J_t1,\quad i b^2 M J_w1 .
                                                                    \tag{2}
$$
确实 $T_{nn}\Omega=b^2(J_t+J_\ell/2)1$，$T(n,b e+k n)\Omega=b^2M J_w1$。只在真空腿上写质量乘法。每个 $B_j$ 涂抹后由实应力与其测试导数给出，故可用通量公式。无需构造逆质量迹的局域原函数。

取 $g\ge0$ 光滑紧支离原点且在 $1/2\le|x|\le 3$ 上为一，$g_R(y)=g(y/R)$，取
$$
     a_R=\int g_R(y)\int m^3 e^{-m|y|}\,d\rho_{2,X}(m)\,dy
                      \asymp R^{-3}.
$$
分别在 $(-\sigma,d_1,y)$ 与 $(\sigma',-d_2,y')$ 取同一 $B_j$，$\sigma,\sigma',d_1,d_2$ 实正，先按分布。记两腿之间 $H_{g_R}$ 的配对除以 $i$ 为 $\mathcal I_R$，第二点在左槽。如 02 实点转动 (2)，写
$$
  G_{\sigma,\beta}(Y)=
     \sqrt{\frac{\beta}{2\pi\sigma}}e^{-\beta Y^2/(2\sigma)},
                 \qquad e_t=e_w=2,\quad e_\ell=0 .
$$
有
$$
 \begin{split}
  \mathcal I_R
     =\int_0^\infty &\frac{d\beta}{4\pi}\,
         \beta^{2e_j}e^{-(d_1+d_2)\beta}
     \int_{\mathbb R}G_{\sigma',\beta}(Y-y')
                     G_{\sigma,\beta}(Y-y)\\
    &\quad\cdot
      \langle V_{j,\bar\sigma'/(2\beta)},
           \mu(g_R(Y+\cdot))V_{j,\sigma/(2\beta)}\rangle\,dY .
 \end{split}                                                        \tag{3}
$$
两槽相同的 $i$ 相位抵消，实轴上的 $b^{2e_j}$ 转到 $b=i\beta$ 保持正号。与实点转动稿的撤磨光相同，转动前给两点加 $e^{-h(a+b)}$，转动时的热时为 $(h+i\sigma)/(2b)$ 和左槽共轭参数，增加的非负整次幂只改善小圆，大圆对固定 $h>0$ 指数衰减。转后 $h\downarrow0$ 用热波的普通范数上盖。对实点的紧内盒，(3) 有任意固定阶的一致导数上盖。对 $\sigma,\sigma'$ 可独立取右半面参数，按式中共轭约定联合全纯且内紧一致有界，仍不付 $R$ 次幂。确实 $Y$ 积分的两 Gaussian 绝对积贡献至多 $C\sqrt\beta$，两热波付 $C\beta^{d_j+1/2}$。$\beta$ 大端由 $d_1+d_2>0$ 控制。

## 先比较同一实盒的两个距离

令 $I_R=\mathcal I_R/a_R$。实参数在任一给定的内紧盒上时，对 $R\ge 2,\ R\le R'\le2R$ 有
$$
                 |I_R-I_{R'}|\le C R^{-\eta}                      \tag{4}
$$
某个 $\eta>0$。先将两点和切口同时作测试，按 02 反楔通量 (2)，两个主项完全相同，余项为 $O(R^{-\eta_0})$ 乘固定测试半范数。这里也允许 $B_t,B_w$，只须在原来应力窗上加 (2) 对应的有限阶实导数，几何余量不变。切口为 $\tau$ 时将 $\sigma,\sigma'$ 分别换为 $\sigma+\tau,\sigma'-\tau$。对角外的小盒可逐个固定，联合测试用盒内 Fourier 展开归结为乘积。由 (3) 差的各阶导数粗界是 $O_k(R^3)$，故可在宽 $R^{-\epsilon}$ 上用高阶消矩的光滑近似单位。先取 $\epsilon$ 充分小保住分布估计的余幂，再取阶数 $k$ 使 $k\epsilon>4$。取回切口 $\tau=0$ 得 (4)。

下取 $d_1=d_2=1,\ y=y'=0$。在 $\sigma=\sigma'=1$ 的固定复邻域内，$I_R-I_{R'}$ 由 (3) 至多 $C R^3$。把 (4) 延拓到一份较小复邻域，
$$
        \sup_{|\sigma-1|,|\sigma'-1|\le c_0}
                   |I_R-I_{R'}|\le C R^{-\eta/2}.                  \tag{5}
$$
具体在固定圆的上下半圆以实直径作好边。趋向直径中心时坏边的调和测度一致趋零。先保持 $\sigma'$ 为实，令第一步坏边份额小于 $\eta/(4(3+\eta))$，再用同样份额延拓 $\sigma'$。取两个半径的较小值即可。由相邻距离及二幂望远镜，$I_R$ 在该小复盒上对 $R\ge2$ 一致有界。只从实盒上主项有界而没有余幂，不能直接作这一步。

## 共轭对角

取 $\sigma=e^{i\alpha},\ \sigma'=\bar\sigma$，$|\alpha|$ 足够小。此时两 Gaussian 成为模方，两波为同一向量，(3) 的被积函数非负。在 $\beta\in[1/4,1/2]$ 与 $|Y|\le1$ 上，标量因子有统一正下界，且
$\mu(g_R(Y+\cdot))\ge\mu(\mathbf1_{R\le|x|\le2R})$。故
$$
     \int_1^2
       \|\mu(\mathbf1_{R\le|x|\le2R})^{1/2} V_{j,t e^{i\alpha}}\|^2dt
                              \le C R^{-3}.                         \tag{6}
$$
对远环求和，再对 $\alpha$ 在固定小段上积分。向量范数平方次调和，在 $|z|=3/2$ 的较小角段上可用固定半径圆盘的面积均值，得到逐点 $C R^{-3}$。有界 $R$ 用普通范数。按长度单位 $a$ 换算，热时换为 $z/a^2$，位置阈值换为 $R/a$，范数付 $a^{-d_j-1/2}$。取 $a^2=2|z|/3$ 给 (1) 的 $k=0$。再缩一次角段，半径 $c|z|$ 的 Cauchy 估计即给全部 $k$。

[flight]: ../../20261211-ising-c4-02-entropy/beam/flight.md
[real]: ../../20261211-ising-c4-02-entropy/beam/longitudinal.md
[frame]: ../../20261211-ising-c4-08-even-spectrum/parabola.md
