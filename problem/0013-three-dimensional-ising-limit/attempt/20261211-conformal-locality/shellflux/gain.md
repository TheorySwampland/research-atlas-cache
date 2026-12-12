# 磁热波在远横剖面上的严格增益

承接[对角可积性 (1)–(6)](diagonal.md)、[点型 (1)–(5)](point.md)、[单条磁质量 (1)–(3)](../light/scalar.md)及其候选前提。这里不作轨道平均，结论对所有实际切线使用同一个常数上盖。坐标取 $2\,du\,dv-dy^2$，$H_F=bG_F$，$G_F=\int F(Y+x)\mu_X(dx)$，$Y=i\partial_k$。$J_X:L^2(\rho_X)\to\mathcal K_X$ 按单条磁质量稿，$N$ 表输入质量，$M$ 表内部质量。记
$$
       j_\epsilon^{(l)}
           =J_X[(\epsilon N^2)^l e^{-\epsilon N^2}],
       \quad l=0,1,\ldots,\qquad \Lambda^2=\int x^2\,\mu_X(dx).
$$
以下 $0<\epsilon\le1$，$0<\eta<(3-4\beta)/10$，$\delta_-=\alpha-1/2,\ \delta_+=\beta-1/2$。

## 结论

写 $\mathcal T_X=\int x^2\min(1,|x|)\,\mu_X(dx)$。则
$$
  \boxed{\quad
       \|\mathcal T_X^{1/2}j_\epsilon^{(l)}\|
                       \le C_{l,\eta}\epsilon^{1/2+\eta},
       \qquad
       \|\mathcal T_X j_\epsilon^{(l)}\|
                       \le C_{l,\eta}\epsilon^{1+\eta}.
     \quad}                                                         \tag{1}
$$
因此对有界实光滑 $g$，各固定阶导数有界，在每个 $Y$ 有
$$
 \boxed{\quad
       G_g(Y)j_\epsilon^{(l)}
       =g(Y)j_\epsilon^{(l)}
          +\tfrac12g''(Y)\Lambda^2 j_\epsilon^{(l)}
                              +O_{g,l,\eta}(\epsilon^{1+\eta})
            \quad\text{于内部 Hilbert 空间} .
       \quad}                                                       \tag{2}
$$
特别若 $g$ 在 $Y$ 附近为零，则
$$
            \|G_g(Y)J_X[N^2 e^{-\epsilon N^2}]\|
                                      \le C_{g,\eta}\epsilon^\eta . \tag{3}
$$
式 (3) 有一整阶的质量平方因子。直接由二阶矩和小长度支撑估计只能给 $O(\epsilon^{-\delta_+/2})$。此页还未求出 (2) 右边 $\epsilon^{-1}\Lambda^2 j_\epsilon^{(1)}$ 的弱分布极限。

## 正热配对

取实非负紧支光滑 $F$，横窗 $f$ 光滑实紧支、离 $\operatorname{supp}F$ 正距。设
$$
    u(s,b)=G_F^{1/2}
        \left[\widehat f(k)e^{-s k^2/(2b)}
                                  J_X[e^{-s N^2/(2b)}]\right]
          \quad(s,b>0)
$$
在 $L^2(dk)\otimes\mathcal K_X$ 中，$\widehat f$ 沿用[热配对稿 (3)](thermal.md)的外部波规范，即 $\widehat f(k)=\int e^{-iky} f(y)\,dy$。对实 $\psi\in C_c^\infty((0,\infty))$，有
$$
 \begin{split}
   &\int\psi(s)\psi(t) f(y) f(z)
           \mathcal K_\tau^F(s,t;y,z)\,ds\,dt\,dy\,dz\\
       &=\int_0^\infty e^{-2\tau b}
              \left\|\int \psi(s)u(s,b)\,ds\right\|^2 db .           \tag{4}
 \end{split}
$$
这里 $\tau>0$ 为右、左楔的 $v$ 坐标绝对值。单切线的等式只须用热配对稿 (3) 前的旋转证明，将 $c_dM^{d-1}$ 换成实际 $J_X1$。具体地，沿 $b$ 的第一象限弧加正虚时 $h$ 时，Gaussian 衰减按该稿所列的 $\min(s,t,h)$ 支付。由 $\rho_X([0,T])\le C(T^{2\delta_-}+T^{2\delta_+})$，在 $|b|=B$ 上两份内部波的范数乘积至多 $C_h(B^{\delta_-}+B^{\delta_+})$，两份横向波再给 $C_h\sqrt B$。这就足够处理零端和无穷端。转到正虚轴后 $s,t$ 各有正下界，$\tau$ 固定，允许 $h\downarrow0$。由磁窗上的连续边界，所得正号与[对角稿 (1)](diagonal.md)所用的异侧通量一致。

记 $\gamma=(3-4\beta)/5$。由[对角稿 (1)](diagonal.md)，(4) 右侧在 $\tau\downarrow0$ 时有有限极限，差为 $O_{F,f}(\tau^\gamma \|\psi\|_{C^m}^2)$。这里 $\psi$ 支在 $[1,2]$，$m$ 为固定整数。正性和单调收敛给
$$
      \int_B^{2B}\left\|\int\psi(s)u(s,b)\,ds\right\|^2db
                   \le C_{F,f} B^{-\gamma}\|\psi\|_{C^m}^2
                                 \qquad (B\ge1) .                   \tag{5}
$$
确实取 $\tau=1/B$，该段上 $1-e^{-2\tau b}$ 有固定正下界；有界 $B$ 段也可用直接 Gaussian 范数界。

## 取消平滑

令 $U_B(x)=u(x,B)$，故 $u(s,Bz)=U_B(s/z)$。实 $x$ 在任意正紧段时，$U_B$ 任何固定阶导数范数至多 $C B^{\delta_+/2}$，只须在 Gaussian 中再乘固定次数多项式。声称
$$
                  \|U_B^{(l)}(1)\|\le C_{F,f,l,\eta}
                                        B^{-1/2-\eta}.              \tag{6}
$$
取 $z_0=3/2$。对任意固定阶数 $n$，取光滑实核 $\chi$ 支在 $(-1,1)$、积分一、从一至 $n$ 阶矩为零，例如在任意正光滑核上乘多项式解有限矩方程。取 $h<1/4$，$\chi_h(z)=h^{-1}\chi((z-z_0)/h)$。在 (5) 取 $\psi=(-1)^l\chi_h^{(l)}$，并在 $z$ 上用 $z_0^l\chi_h(z)$ 平均，得到
$$
   \left\| z_0^l\iint
                \chi_h(s)\chi_h(z)\partial_s^l U_B(s/z)\,ds\,dz
   \right\|\le C B^{-(1+\gamma)/2}h^{-m-l-3/2}.
$$
其中 $db=B\,dz$，在 $z$ 上用 Cauchy 不等式。左端向量与 $U_B^{(l)}(1)$ 相差至多 $C_n h^{n+1} B^{\delta_+/2}$，由两个变量的 Taylor 展开和核的矩条件。先取 $h=B^{-\kappa}/8$，$\kappa>0$ 满足 $\kappa(m+l+3/2)<\gamma/2-\eta$，再取 $n$ 充分大，得 (6)。

把 $B$ 换为 $1/(2\epsilon)$。由此对外部波
$$
       \widehat f(k)\,J_X[(\epsilon(k^2+N^2))^l
                                          e^{-\epsilon(k^2+N^2)}]
$$
作用 $G_F^{1/2}$ 的范数至多 $C\epsilon^{1/2+\eta}$。可将括号中 $k^2$ 删除。先在多项式中用二项式展开，$k^{2j}\widehat f(k)$ 的原像仍支在原横窗中，故有限项均可用相应的 (6)。再把横向 Gaussian 换成一，未乘 $G_F^{1/2}$ 的误差已至多 $C\epsilon^{1-\delta_+/2}$，因 $|1-e^{-\epsilon k^2}|\le\epsilon k^2$ 且 $f$ 迅降。故
$$
     \int |f(Y)|^2\langle j_\epsilon^{(l)},
                             G_F(Y) j_\epsilon^{(l)}\rangle\,dY
                                      \le C\epsilon^{1+2\eta}.
$$
傅里叶常数并入 $C$。选 $f$ 支在零附近，取 $F$ 在 $1\le|x|\le2$ 的共同小平移上恒一，仍非负且支与 $f$ 分开。于是
$$
       \langle j_\epsilon^{(l)},\mu_X\{1\le|x|\le2\}
                                  j_\epsilon^{(l)}\rangle
                                 \le C\epsilon^{1+2\eta} .          \tag{7}
$$

## 全部横向环带

按[单切线质量规范](../light/scalar.md)及[几何换元](../../20261211-ising-c4-02-entropy/balance/ward.md)，令 $X_R=\sigma_{\log R}X$，$U_R$ 从 $X_R$ 的内部空间搬回 $X$，则
$$
 \begin{aligned}
     d\rho_{X_R}&=(R K_X(R))^{-1}(N\mapsto RN)_*d\rho_X,\\
     U_R J_{X_R}f &=(R K_X(R))^{-1/2}J_X[f(RN)],\\
     U_R \mu_{X_R}(A) U_R^{-1}&=\mu_X(RA).
 \end{aligned}
$$
第二行由单磁波换单位及第一行的范数即可核对。取 $R\ge\sqrt\epsilon$，将 (7) 用于 $\epsilon/R^2$，得
$$
       \langle j_\epsilon^{(l)},\mu_X\{R\le|x|\le2R\}
                                      j_\epsilon^{(l)}\rangle
            \le C R K_X(R)\,(\epsilon/R^2)^{1+2\eta}.
$$
$R K_X(R)$ 在 $R\le1$ 时至多 $C R^{-2\delta_+}$，在 $R\ge1$ 时至多 $C R^{-2\delta_-}$。乘 $C R^2\min(R,1)$ 后按二幂段相加，小端因 $1-4\eta-2\delta_+>0$ 而可和，大端也可和。$|x|<\sqrt\epsilon$ 直接用质量一和 $\|j_\epsilon^{(l)}\|^2\le C\epsilon^{-\delta_+}$，代价 $O(\epsilon^{3/2-\delta_+})$。这证 (1) 第一式。

最后 $0\le\mathcal T_X\le\Lambda^2$。对任意 $\kappa>0$ 和任意整数 $n$，
$$
    \|\mathbf1_{\Lambda>\epsilon^{1/2-\kappa}}
                    \Lambda^2 j_\epsilon^{(l)}\|\le C_{\kappa,l,n}
                                                     \epsilon^n .
$$
这由磁质量稿 (2) 及其 Gaussian 二幂证明直接得到。把质量波在余弦长度上分成长度 $\lesssim\sqrt\epsilon$ 和 $\asymp 2^m\sqrt\epsilon$ 的光滑片，后一类在质量侧有 $C_{p,l}e^{-c4^m}(1+\sqrt\epsilon N)^{-p}$ 上盖。乘 $\Lambda^2$ 后每片多付 $C4^m\epsilon$，过给定阈值只需对 $2^m\gtrsim\epsilon^{-\kappa}$ 求尾。故在短长度段用 (1) 首式，先把其中 $\eta$ 选得稍大，再以充分小的 $\kappa$ 吸收损失，即得 (1) 第二式。由质心零，三阶 Taylor 余量的绝对值被 $C_g x^2\min(1,|x|)$ 上盖，遂得 (2)、(3)。所有固定次 $Y$ 导数也有同样的估计。

**范围**　这是一阶法向作用的热正规化结论。没有用裸磁点法向导数与 $H_g$ 直接相乘。即使在远横位置，单靠 (3) 也还未得到任意普通时间实位移下的法向导数。
