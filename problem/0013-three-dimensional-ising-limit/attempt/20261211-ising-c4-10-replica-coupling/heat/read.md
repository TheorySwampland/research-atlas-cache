# 形状读数在有号变换两侧的算子范数

ising-max-10，Lacia。接[前沿限制 (1)](delay.md)（15ff48b9），同一实际切线及全部候选前提。$R=\mathbf1_{u>0}\mathscr F\mathcal B$，未作等距归一，$\|R\|\le\sqrt2$。$\nu=(1/\Lambda)_*\mu$ 在正长度上读，$\eta$ 是静止形状。$\mathcal P_1$ 上的距离为 $W_2$。用 $\Delta_F T=F(\eta)T-TF(\nu)$，先取实有界 $F$。不需要任何尺度平均。

## 两份不同的长度

任取两份连续有界实函数 $F,G$ 于 $\mathcal P_1$，$\sigma>0$。若
$$
      F(b)-G(a)\le-\sigma\log c(a,b)\qquad(a,b\in\mathcal P_1),
$$
则对 $\Re s=\sigma$，有
$$
  \boxed{\qquad
    R_s=u^s R\Lambda^{-s},\qquad
    \big\|e^{F(\eta)}R_s e^{-G(\nu)}\big\|\le\sqrt2 .
   \qquad}                                                          \tag{1}
$$
幂先取在输入长度内紧带。若有零长度，把逆幂在该点取零。事实上 $R$ 在此处也为零。

记 $\widetilde u=u e^{F(\eta)/\sigma}$，$\widetilde l=\Lambda e^{G(\nu)/\sigma}$。则
$$
                \mathbf1_{\widetilde u>t}R\mathbf1_{\widetilde l\le t}=0
                                    \qquad(t>0).
$$
为验证这一式，在输出形状上按 $F$ 的值取可数个振幅不超过 $\epsilon$ 的 Borel 片 $B$。对 $\widetilde l\le t$，
$$
        h_B(\mu)
           \le\Lambda\exp\left(\frac{G(\nu)-\inf_B F}{\sigma}\right)
           \le t\,e^{-\inf_B F/\sigma}.
$$
由前沿限制，落到 $B$ 的输出必有 $\widetilde u\le t e^{\epsilon/\sigma}$。送 $\epsilon\downarrow0$ 即得。于是
$\|\mathbf1_{\widetilde u>t}R v\|\le\sqrt2\|\mathbf1_{\widetilde l>t}v\|$。积分权 $2\sigma t^{2\sigma-1}dt$，两侧纯相位另行去掉，得到 (1)。

若 $F$ 的 Lipschitz 常数为 $L$，则对任意 $z\in\mathbb C$，由 $-\log c(a,b)\ge W_2(a,b)^2/2$，
$$
        \|e^{zF(\eta)}R_s e^{-zF(\nu)}\|
               \le\sqrt2\exp\left(\frac{(\Re z)^2L^2}{2\sigma}\right).
$$
用圆周 $|z|=\sqrt{n\sigma}/L$ 取导数，得每个整数 $n\ge1$ 的上盖
$$
  \boxed{\qquad
        \|\Delta_F^n R_s\|\le\sqrt2\,n!
                         \left(\frac{eL^2}{n\,\Re s}\right)^{n/2}.
           \qquad}                                                  \tag{2}
$$
$L=0$ 时直接为零。有限个不同函数的混合式可用极化。此处无角谱或测量空间维数常数。

## 固定宽度的投影

对 $0<a<b$，令 $T=\mathbf1_{u>a}R\mathbf1_{\Lambda\le b}$。同样只靠前沿限制，得到
$$
  \boxed{\qquad
       \|\Delta_F^n T\|
           \le\sqrt2\,n!\left(\frac{e L\sqrt{2(1-a/b)}}{n}\right)^n .
          \qquad}                                                   \tag{3}
$$
确实若 $F(\nu)\le l$，则落到 $u>a,\Lambda\le b$ 的输出有
$F(\eta)\le l+L\sqrt{2(1-a/b)}$。在此门槛上方先加任意正余量作单个 $B$，用 (1) 的前沿输入即可。换 $F$ 为 $-F$ 同样成立。以正实权指数的分层积分得
$$
       \|e^{z F(\eta)}T e^{-z F(\nu)}\|
               \le\sqrt2 \exp\big(|\Re z| L\sqrt{2(1-a/b)}\big),
$$
再用导数上盖。取 $a=t-C,b=t+C$ 时，(3) 是固定偏移窗间的 $O_{n,C,L}(t^{-n/2})$。取伴随后用于 08 [有号平移 (1)](../../20261211-ising-c4-08-even-spectrum/charge/translate.md) 的右移波，常数不随输入而变。不包括前沿之外的整份波，也没有断言无标记投影收敛有这个速率。
