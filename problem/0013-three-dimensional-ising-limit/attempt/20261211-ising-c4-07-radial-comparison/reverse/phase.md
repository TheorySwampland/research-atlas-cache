# 任意形状函数在两槽中的定量比较

Lacia，ising-c4-07。采用[实轴配对 (1)–(7)](bridge.md)、[谱测度的带权耦合 (1)–(5)](coupling.md)、[复频率分解 (3)](factor.md)及各自的候选前提。本页在实轴允许任意两份合格的波，内点的单迹应用不要求模期望有限。$X=\mathcal P_2$ 用 $W_2$ 距离，$\sigma$ 是未归一真位置，$\omega=M\tau$ 是质量加权天球形状。以 $b_G=\|G\|_\infty,\ l_G=\operatorname{Lip}(G)$ 记两份常数。

## 结论

对[实轴稿](bridge.md#结论)中 $v,w$ 的共同域，$\|v\|,\|w\|\le1$，取任意有界 Lipschitz 函数 $G$ 于 $X$，$s,t>0$ 且 $s/t$ 在固定正紧段。置 $D=\delta_t(v)+\delta_s(w)$。则
$$
 \boxed{\quad
 \begin{aligned}
    &|\langle W_t v,G(\sigma)i C_W W_s w\rangle
           -\langle v,G(\omega)(s/t)^{iL} C_+w\rangle|\\
    &\hspace{25mm}\le C\big(b_G D+l_G\sqrt{D/t}\big) .
 \end{aligned}
       \quad}                                                       \tag{1}
$$
常数只依赖所取比值紧段。$C_+$ 只在标准部分作用。对同向的 $W_s w$ 和 $(s/t)^{iL}w$，当 $|s/t-1|$ 有固定正下界时同样成立。对三迹反交换分支上的固定单迹紧质量波，(1) 右端为 $O((b_G\log t+l_G\sqrt{\log t})/t)$。

对[复频率稿](factor.md#结论)中给定的开上半平面紧集 $D_0$，可取稍大的内部紧集 $D_1$。令
$$
             q_N=\epsilon_N(D_1)+1/N .
$$
对 $z,w\in D_0$，任意有界 Lipschitz 函数 $G$ 于单位形状空间 $\mathcal S$，有
$$
 \boxed{\quad
 \begin{aligned}
   &|\langle m(Nz),G(\nu)m(Nw)\rangle
               -\langle h(z),G(\tau)h(w)\rangle|\\
   &\hspace{25mm}\le C_{D_0}\big(b_G q_N+l_G\sqrt{q_N/N}\big) .
 \end{aligned}
       \quad}                                                       \tag{2}
$$
此处 $\nu$ 为按真长度归一的形状。因而在[实轴二阶式 (1)](../nulljump/rate.md#结论)下，右端为
$O_{D_0}((b_G\log N+l_G\sqrt{\log N})/N)$。对数系数为零时去掉两项的对数。比[原形状稿 (1)](factor.md#结论)要求略大紧集上不带测量的总量误差，允许 $o(\sqrt{N/q_N})$ 的 Lipschitz 常数而仍有趋零的误差，只需振幅有界。

## 实轴的变动相位

先令 $g$ 是 $X$ 上的实有界 Lipschitz 函数。对 $\rho\in\mathbb R$，由[任意实相位 (5)](coupling.md#谱窗与实相位)
$$
   F^\rho(z)
       =e^{iz(\rho g(\omega)+\rho^2 l_g^2/2)}
                         F(z)e^{-iz\rho g(\sigma)}
$$
是上半平面全纯收缩，因为
$\rho(g(\sigma)-g(\omega))-\rho^2 l_g^2/2\le W_2(\sigma,\omega)^2/2$。
它在非零实边界仍有 $F^\rho(r)F^\rho(r)^*=I$。

令 $f=t^{iL}v,\ f^\rho=e^{it(\rho g(\omega)+\rho^2 l_g^2/2)}f$。取[实轴导数 (6)](bridge.md#实轴的导数只需一阶绝对矩)的同一导数，因两端新增的指数有界，标量
$\langle f^\rho,F^\rho(t+h)F^\rho(t)^* f^\rho\rangle$
在 $h=0$ 的导数除以 $i$ 为
$$
   a_t^\rho(v)=a_t(v)
        +\rho\big(\langle f,g(\omega)f\rangle
                -\langle W_t v,g(\sigma)W_t v\rangle\big)
        +\rho^2 l_g^2\|v\|^2/2,\qquad
                          a_t(v)=\delta_t(v)/(2t).
$$
所有实 $\rho$ 上都非负，见[边界恒等 (7)](bridge.md#边界恒等与两点比较)，故
$$
             0\le a_t^\rho(v)\le 2a_t(v)+\rho^2 l_g^2\|v\|^2.
                                                                    \tag{3}
$$
负点 $-s$ 处取 $h_s=C_+s^{iL}w$ 及 $h_s^\rho=e^{-is(\rho g(\omega)+\rho^2 l_g^2/2)}h_s$，导数也按 (3) 以上盖 $2 a_s(w)+\rho^2 l_g^2\|w\|^2$ 控制。只用未变动时的负侧导数和一个非负二次式，无需测量保持 $\operatorname{Dom}\Lambda$。

在正核上用两点 Cauchy，作为[实轴配对 (4)](bridge.md#结论)的同一计算，置 $u=-s-t$，得到
$$
 \begin{split}
   &|\langle W_t v,e^{iu\rho g(\sigma)} i C_W W_s w\rangle
       -\langle f,e^{iu(\rho g(\omega)+\rho^2l_g^2/2)} h_s\rangle|\\
   &\quad\le |u|
       \sqrt{(2a_t(v)+\rho^2 l_g^2)(2a_s(w)+\rho^2 l_g^2)}.
 \end{split}
$$
取 $\rho=\xi/u$，删去第二项中常数相位多付 $|u|\rho^2 l_g^2/2$。右边与这项合起来至多
$C(D+\xi^2 l_g^2/t)$。同向两点时改用 $u=s-t$。

取 $G$ 实、$B\ge b_G,\ B>0$，令 $g=G/B$。在 $[-1,1]$ 取等于恒等的固定光滑紧支函数，对刚得的估计按它的 Fourier 反演积分。乘回 $B$，得到误差上盖
$$
                     C\big(BD+l_G^2/(tB)\big).
$$
在 $B\ge b_G$ 上取下确界，得 (1)，$D=0$ 时也可让 $B\to\infty$。复函数按实虚部分开。两点变形的方法采用[变形切口 (3)–(4)](../nulljump/shape.md#从任意实频率差到全部内点)，这里的相位可直接是整枚概率谱点的非线性函数。

## 内点上的两波

先对 $X$ 上实测试 $G$ 且 $b_G\le1$，证明下列比较。$z,w$ 在固定开上半平面紧集，$u_z,u_w$ 是底空间任意两枚范数至多一的波，记
$$
     F_\zeta=F(2N\zeta),\qquad v_\zeta=F_\zeta u_\zeta,\qquad
                 \Delta_\zeta=\|u_\zeta\|^2-\|v_\zeta\|^2
                         \quad(\zeta=z,w).
$$
则
$$
 \boxed{\quad
      |\langle u_z,G(\sigma)u_w\rangle-\langle v_z,G(\omega)v_w\rangle|
                \le C\big(\Delta_z+\Delta_w+l_G^2/N\big).
      \quad}                                                       \tag{4}
$$
两波不需要随参数全纯。

置 $g=(2+G)^{-1}$，于是 $1/3\le g\le1$，$l_g\le l_G$。对 $\lambda\ge0$，取
$$
     U=\lambda g(\sigma),\qquad
     V_1=\lambda g(\omega)+d_\lambda,\qquad
                d_\lambda=\lambda^2 l_g^2/(4N).
$$
因 $U(\sigma)-V_1(\omega)\le N W_2(\sigma,\omega)^2$，[实相位比较 (5)](coupling.md#谱窗与实相位)给
$$
                  e^{i\zeta V_1} F_\zeta e^{-i\zeta U}
$$
为解析收缩。用其 $I-F^*F$ 次序的正核，在 $\zeta=z,w$ 两处分别取测试 $e^{i\zeta U}u_\zeta$。对角的分子为
$$
   B_\lambda(\zeta)=
       \big\|e^{-(\Im\zeta)U}u_\zeta\big\|^2
                        -\big\|e^{-(\Im\zeta)V_1}v_\zeta\big\|^2 .
$$
这里有 $c,C>0$ 只依赖参数紧集，使
$$
       0\le B_\lambda(\zeta)\le
            C e^{-c\lambda}\big(\Delta_\zeta+\lambda^2 l_g^2/N\big).
                                                                    \tag{5}
$$
具体令 $y=\Im\zeta$。原测试 $e^{-2y\lambda g}$ 的上盖为 $e^{-2y\lambda/3}$，Lipschitz 常数至多该上盖乘 $2y\lambda l_g$。用[运输比较 (4)](coupling.md#结论)，其中虚高为 $2Ny$，再为 $d_\lambda$ 付至多 $2 y d_\lambda e^{-2y\lambda/3}$。用二次不等式吸收混合项即得。

取 $\eta=w-\bar z$。由核的 Cauchy 不等式，在
$$
         \langle u_z,e^{i\eta\lambda g(\sigma)}u_w\rangle
               -\langle v_z,e^{i\eta\lambda g(\omega)}v_w\rangle
$$
取模，至多 $C\sqrt{B_\lambda(z)B_\lambda(w)}$ 加上
$|\eta|d_\lambda e^{-(\Im\eta)\lambda/3}$，后项因为删掉了 $e^{i\eta d_\lambda}$。在 $\lambda=0$ 就有不带测量时的误差上盖。再用
$$
               (-i\eta)\int_0^\infty e^{i\eta\lambda g}\,d\lambda
                                      =g^{-1}=2+G ,
$$
按 (5) 积分后减去常数二，即得 (4)。这里利用了两点在上半平面内部，实边界上的 $\eta$ 不满足所用的绝对积分条件。

## 取回角标签

按[解析分解 (3)](factor.md#解析分解)，在 (4) 取
$$
              u_\zeta=A_N(\zeta)f_\zeta,\qquad
              v_\zeta=-e^{i\pi/4}(2N)^{iL}T_N(\zeta)f_\zeta .
$$
$f_\zeta$ 取共同正紧支撑内的光滑有界族，范数界若超过一先统一归一化。用[内点换元 (6)](../nulljump/rate.md#在开半平面恢复内部标签)，对任一固定紧轮廓上的两参数，
$$
            \Delta_\zeta\le C\left(\epsilon_N(D_1)+1/N\right)
$$
只要 $D_1$ 包含全部 $2r^2\zeta$，其中 $r$ 遍历公共支撑。

取 $\mathcal S$ 上实 $G$，$b_G\le1$，如[归一形状截断](factor.md#对任意-lipschitz-乘子的交织)在 $X$ 上用
$\chi(\Lambda)G(\nu)$ 和 $\chi(M)G(\tau)$，共同 Lipschitz 常数至多 $C(1+l_G)$。于是 (4) 和同一内点换元给
$$
 \begin{aligned}
  \bigg|\int \overline{f_z(r)}f_w(r)\big[
       &\langle m(2Nr^2z),G(\nu)m(2Nr^2w)\rangle\\
        &-\langle h(2r^2z),G(\tau)h(2r^2w)\rangle\big]dr\bigg|
                      \le C\left(q_N+l_G^2/N\right).
 \end{aligned}
$$
在[同稿 (5) 的轮廓证明](factor.md#带形状的下界)取 $\int|f|^2dr=1$，分母用相同的 $z-z_0/(2r^2)$ 和 $w-w_0/(2r^2)$。两个轮廓积分给 $z_0,w_0\in D_0$ 的逐点比较，误差仍为右侧。按 $B\ge b_G$ 归一再优化，与 (1) 的末步相同，得 (2)。

(2) 没有控制任意不连续事件的总变差距离。若用线性斜坡读一处闭集，可在宽 $r$ 邻域付 $O(q_N+r^{-1}\sqrt{q_N/N})$ 的误差。特别小的两位置窗还可用[固定权重的专门上盖 (2)](factor.md#结论)。
