# 只用奇横分量的剪切质量反演

固定一枚实际切线。采用[剪切 Stieltjes 公式 (3)–(5)](../midpoint/stieltjes.md#静止转动和上盖)及该页[奇分量的接触消去至 (9)](../midpoint/stieltjes.md#消去横向接触)。以下给出从 (9) 到该页 (1)–(2) 的另一条短证。可略去该页全部偶分量的高质量分析和二次差。仍只在 $0<w<1,\ k\ne0,\ N>0$ 的开域测试。

记
$$
      s=1-w,\qquad t=N^2,\qquad r=M^2,\qquad
      T=(k^2+t)/w,\qquad u=T+w q^2,\qquad
                  \lambda=T-t+s q^2 .
$$
在 $k$ 的任一符号片作坐标变换，按广义函数拉回，$T>t/w$。置 $\rho=d\rho_X(N)$，
$$
      U=\int_M H,\qquad I_q=\int_M\frac{H}{r+q^2},
           \qquad B_q=(A_q R_\lambda)(N)\rho .
$$
$H$ 为该稿的剪切核，$q\ne0$。在这些坐标上有
$$
             (\partial_s+r\partial_T)H=0
$$
因为不变量是 $T-t-sr$。具体地，[静止转动 (3)](../midpoint/stieltjes.md#静止转动和上盖)的向量场在 $(s,T)$ 上的两分量为 $-2wk,-2wkr$。故 $D_q=\partial_s-q^2\partial_T$ 给
$$
                       D_q I_q=-\partial_T U,\qquad D_q B_q=0 .
                                                                    \tag{1}
$$
首式可先将 $M$ 限于光滑内紧片，因为 $D_q H=-(r+q^2)\partial_T H$，分母完全约去。去截断时只有 $I_q,U$ 两份有限测度积分，分布微分连续，由原稿 (5) 的二幂可和上盖即可。次式直接用 $\lambda$ 不变和[磁预解式 (1)](../light/formfactor.md#公式)的变参数读法。

现在[奇分量公式 (9)](../midpoint/stieltjes.md#消去横向接触)给
$$
     I_q=\frac{w U}{u}+\frac{2\pi}{q^2 u}\rho-\frac{2\pi}{q^2}B_q
           =\frac{2\pi}{q^2 T}\rho-\frac{2\pi}{q^2}B_q
                                    +\frac{w}{u}V ,
                  \qquad V=U-\frac{2\pi}{T}\rho .
$$
代入 (1)，得 $D_q(wV/u)=-\partial_T V$。由 $D_q u=-2q^2$，
$$
      w\partial_s V+T\partial_T V+
                         \left(-1+\frac{2wq^2}{T+wq^2}\right)V=0.
$$
前两项不含 $q$，而 $2wq^2/(T+wq^2)$ 关于 $q^2$ 严格递增。取两个不同平方的 $q$ 并相减，系数为处处非零的光滑函数，故 $V=0$。从而
$$
            \boxed{\qquad
              \int_M H=\frac{2\pi}{T}\rho,\qquad
              \int_M\frac{M^2}{M^2+q^2}H=U-q^2 I_q=2\pi B_q .
            \qquad}
$$
全过程没有使用 $\int_M M^2H$ 是否存在，也不需在 $w=1$ 直接取值。
