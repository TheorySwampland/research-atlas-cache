# 固定正质量带上的高能量与大角频率

Lacia，ising-max-02。题定三维最近邻单位耦合、精确临界、零场无限体积自由态，固定一条实际磁切线 $X$。采用[复奇点 (2)–(5)](pole.md)（c1fd3f23，Git blob 04c48fa8e8f6）、[普通角标架 (1)–(2)](../front/hankel.md)（890e525ba2d8）及各自候选前提。这里去掉 $A$ 左侧的 $e^{-a}$，只作实变量计算。$J$ 为普通空间转动，$S$ 为带号静止自旋，$E$ 为物理能量。$H=M^2$ 是内部质量平方，$Q=\Lambda^2$。用
$$
       \eta=e^{-a-b}\Phi,\qquad \xi=\sqrt2 A\eta,\qquad
       A=b(-\partial_k^2+Q)/\sqrt2,\qquad 2ab=M^2+k^2 ,
$$
其中横导数保持 $b$。$\xi$ 是普通向量，由[零旋转 (3) 后](tilt.md)去掉单磁投影的二幂段估计。记 $n(t)=\langle\Phi,e^{-tH}\Phi\rangle$，$n(t)\asymp h_X(1/\sqrt t)^2$。

## 普通角的必要代价

若 $X$ 未全场伸缩固定，存在正紧质量带 $I$、有限 $j$ 使对每个非空开段 $L\Subset(0,\infty)$，对全部充分大的 $R$，有
$$
   \boxed{\quad
    \|\mathbf1_{R\le E\le2R}\mathbf1_{J/E^{3/2}\in L}
             \mathbf1_{M\in I,\ |S|\le j}\xi\|
                     \ \ge\ c_{X,L}\, R^{-5/4} n(R) .
    \quad}                                                          \tag{1}
$$
也允许 $L\Subset(-\infty,0)$。上式的四枚物理量强对易。沿同一质量与自旋带，用
$$
              s_*=(5+4\delta_+)/6<1
$$
有 $\|\mathbf1_{1<E<R}|J|^{s_*}\mathbf1_{M\in I,\ |S|\le j}\xi\|^2\gtrsim\log R$。确实 (1) 每个二幂带都付严格正量，因 $n(R)\gtrsim R^{-\delta_+}$。故只要在每个正紧质量、有限静止角带，这份 $s_*$ 阶普通角图有限，就迫使该条切线全场伸缩固定。也可以只要求沿一列有严格次对数的截断平方上盖。若 $X$ 固定，$\xi$ 在静止零行，按复奇点稿的固定式等于
$(1+2\delta-2a)\eta$，普通角只见 $0,\pm1$，$\delta$ 为磁维数减半。这里逐条的结论不需伸缩权或角频率平均。

## 实轴剖面

在无旋转标架按 $dE\,d\theta$ 分解，正质量壳用
$$
   p=\sqrt{E^2-m^2},\quad
   k=p\sin\theta,\quad b=(E-p\cos\theta)/\sqrt2,\quad
              t=(2b)^{-1},\quad U(t)=e^{-tH}\Phi .
$$
转入保持 $b$ 的内部基底，记波为 $G_E(\theta)$。由复奇点稿 (2) 的同一微分，
$$
     G_E(\theta)=e^{-b-t k^2}
                 \left[(1-2t k^2) U(t)+b Q U(t)\right] ,
                                                                    \tag{2}
$$
$t$ 仍按输出质量代入。由该稿 (4)，可在固定长度、固定有限静止角内取 $v$，使在 $\operatorname{int} I$ 上的分布
$$
          D(f)=\langle v,f(M)Q Z\rangle
$$
不为零。注意 $v$ 本身未作质量截断。任取光滑内紧 $f$，令
$$
    f_E(m)=\frac{f(m)n(E)}{m^2 n(\sqrt2 E/m^2)},\qquad
    h_E(\theta)=\langle v,f_E(M)G_E(\theta)\rangle .
$$
则对 $x$ 在每个固定紧段有一致极限
$$
 \boxed{\qquad
       \frac{E}{n(E)} h_E(x/E^{3/2})
               \ \longrightarrow\
         \frac1{2\sqrt2}\,D\!\left(f(m)e^{-\sqrt2 x^2/m^2}\right).
       \qquad}                                                      \tag{3}
$$
实际上，对 $|x|\le E^{1/8}$，$E b$ 保持正紧，
$$
     E b=\frac{m^2}{2\sqrt2}+O_I((1+x^2)/E),\qquad
     E k^2=x^2+O_I((x^2+x^4)/E^2) .
$$
这些展开允许任意固定阶 $m$ 导数。$U(t)$ 直接取输出值 $e^{-t m^2}\Phi$，在紧带指数小。对 $Q U(t)$ 用复奇点稿 (5)，参数 $\zeta=t/E$ 现在是 $m$ 的光滑函数族，各阶导数有共同界。该处输出谱代入的证明仍适用，即先按质量参数作光滑截断及 Fourier 级数，项中用质量窗在长度权反对偶的多项式上盖。故 $Q U(t)$ 的配对可用 $n(t)QZ$ 代替，误差除以 $n(E)$ 后为 $O(E^{-\eta_*/2})$ 乘固定有限阶的乘子半范数，$\eta_*>0$ 为低质量首项的余幂。$t k^2$ 在此段下界为 $c x^2$，所以半范数至多为 $(1+|x|)^C e^{-c x^2}$ 乘常数。$n(t)/n(\sqrt2 E/m^2)$ 在紧 $x$ 段连同所需 $m$ 导数一致趋一，得 (3)。

在全部 $-\pi\le\theta\le\pi$ 上，固定 $I$ 的 $\mathbf1_I(M)G_E(\theta)$ 另有 $C_I E^{C_I}$ 普通范数上盖。确实 $b$ 在 $[c_I/E,C E]$，$b,k$ 的有限次 $m$ 导数至多付多项式，按复奇点稿 (3) 前的普通图估计与质量参数代入即可。于是 (3) 允许在 $x$ 上乘任意 Schwartz 窗积分，$|x|>E^{1/8}$ 只需该多项式上盖，按 $2\pi E^{3/2}$ 周期延长左边亦同。

## 去标架相位

取 Schwartz 窗 $\psi$，令 $\widehat\psi$ 非负、非零，光滑紧支在 $L$ 内，普通角符号相反时把支撑换成 $-L$。于是
$$
           c_\psi(m)=\int_{\mathbb R}
                  \overline{\psi(x)} e^{-\sqrt2 x^2/m^2}dx>0
$$
在 $I$ 上光滑且有正下界。选 $f$ 使 $D(f c_\psi)\ne0$，因 $D\ne0$ 可行。令 $\psi_E(\theta)$ 为 $\psi(E^{3/2}\theta)$ 的圆周周期化。(3) 给
$$
          \int_{-\pi}^{\pi} \overline{\psi_E(\theta)} h_E(\theta)
                    \,d\theta
                \ \sim\ \frac{n(E)}{2\sqrt2\,E^{5/2}}D(f c_\psi).
                                                                    \tag{4}
$$
$\|\psi_E\|_2\le C E^{-3/4}$，其 Fourier 级数只支在指定符号的 $E^{3/2}\operatorname{supp}\widehat\psi$。要在无旋转标架测试 $\xi$，将内波 $\overline{f_E}(M)v$ 乘以 $\psi_E$，再按保持 $b$ 的标架逆变换。在 $|S|\le j$ 上，这项逆变换在各行是
$$
       \left(\frac{\sqrt2 b+m-ik}{\sqrt2 b+m+ik}\right)^{\pm S}
$$
乘常酉，见普通角稿的光轴拉回公式。$m\in I$ 使分母模有共同下界，实边的模为一，故任意第 $l$ 阶角导数至多 $C_{I,j,l} E^l$。将此因子 Fourier 展开，只留 $|\ell|\le c E^{3/2}$，误差在上确界范数为 $O_N(E^{-N})$，任取固定 $c>0$，用任意阶分部求和即可。取 $c$ 小于所选频率紧支到开段边界的距离的一半。无旋转标架中 $J$ 角号与 Fourier 号的差别除选定符号外，最多是固定的 $j$。因此截后测试确在 (1) 的普通角带内。截前后 (4) 之差为任意幂小，由前述普通图上盖。这里不能只把相位在小角段按一致小量换成一，配对中 $v$ 的有限长度性质可能被单独的静止角投影破坏。

以 $C E^{-3/4}$ 除 (4)，得到几乎处处 $E$ 的角带普通范数下盖 $c n(E)E^{-7/4}$。在 $R\le E\le2R$ 上平方积分，以 $n(E)\asymp n(R)$ 得 (1)。若所有实际切线的上述逐带检验均通过，即接[全格距和任意正归一化](../glancing/family.md#全格距混合矩及正归一化)。目前还未证真实普通角有此正则性。

## 共同谱上界

令 $P$ 为与 $A$ 同单位的全方向共同谱上界。记 $E_R$ 为 (1) 的整个联合谱投影。由普通角稿 (1)，存在 $c_L>0$ 使
$$
      \|E_R\mathbf1_{P\le c_L R^2}\|_{\rm op}
                          \le C e^{-c R^{3/2}} .
$$
因为在该 $E$ 带，所留普通角 $|J|\ge c R^{3/2}$，该稿分母阶乘的指标 $\ell=2\max(|J|,|S|)$。分子至多 $C R^{3/2}(C\sqrt{c_L} R^{3/2})^\ell$，故逐角相对于输入自身该角块指数小，平方求和即可。不需要 $P$ 保质量带或静止角带。因此在同一未固定分支，
$$
     \|E_R\mathbf1_{P>c_L R^2}\xi\|
                   \ \gtrsim\ R^{-5/4} n(R).                        \tag{5}
$$
允许 $P$ 投影作用在 (1) 的质量和静止角截断**之后**再测 $E_R$，同样从低端误差得到。这给未截断及该截断后的 $P^{5/8+\delta_+/2}$ 图发散，因 (5) 对所有充分大 $R$ 成立。该次序与把 $P$ 当成联合谱中的第五个坐标有区别。
