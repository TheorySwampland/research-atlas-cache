# 增长阶数的真实硬截断

沿用[顶点稿 (1)–(8)](apex.md)的全部符号、假设和候选前提。这里上盖对 $j$ 显式，尤其允许 $j$ 在一段 $q$ 的幂内变化。固定 $0<\kappa<1$，$\rho=q^{-1+\kappa}$，将顶点稿 (5) 中的 $\chi$ 取为二阶 Gevrey 实紧窗，即 $\|\partial^\alpha\chi\|_\infty\le C^{1+|\alpha|}(|\alpha|!)^2$。可由标准台阶 $e^{-1/t}\mathbf1_{t>0}$ 拼接，非零区以半径 $ct$ 的圆盘 Cauchy 上盖再对 $t$ 优化。取整数
$$
                1\le j\le q^{\kappa/3},\qquad q\ge2 .
$$

## 结论

写 $A_{\pm q}=\mu(e^{\pm iqx})$，令 $Z_{q,j,\pm}$ 为顶点稿 (5) 的指数版本，即余弦真波加减 $i$ 乘正弦真波。记
$$
      H_{q,j,\pm}
         = i^j b^{j+2} q^{2j+2} A_{\pm q}J
                  [(m^2+q^2-M^2\mp2v q)^{-j-1}] .
$$
按顶点稿 (7)，先作内部乘子，最后才代入 $M,v$。有共同常数 $c,c_1,C>0$ 及整数 $B$，均不依赖于 $j,X,q$，使
$$
 \boxed{\begin{aligned}
     &\|P_{cq}(Z_{q,j,\pm}-H_{q,j,\pm})\|
                                \le C\exp(-c_1 q^{\kappa/2}),\\
     &\|P_L Z_{q,j,\pm}\|
             \le C q^B(1+L)^B
                   \frac{(C q^{1+\kappa})^j}{j!}, &&L\ge1,\\
     &\|P_L(Z_{q,j,\pm}-i^j b^{j+2} A_{\pm q}V_{q,j})\|
                  \le C^{j+1}q^{-1+\delta} L^{j+4}, &&1\le L\le cq .
 \end{aligned}}                                                      \tag{1}
$$
没有对 $H_{q,j,\pm}$ 在 $D>cq$ 的读法作要求。第二行在 $j>q^{\kappa/3}$ 时仍成立。各阶余弦和正弦分量的局域支撑均只加 $4\rho$。第一行应在合成有抵消的多项式之前使用，第三行只供分项绝对估计。

## 频窗内的两锥界

在归一动量变量 $\xi=k/q$ 中，设 $R^\pm_q$ 为 $P_{cq}$ 的两锥分裂，对应顶点稿 (3) 的过去和未来部分。取同一份常数扣除或保持原来的 $\theta$ 均可。由顶点稿 (2)–(3)，两份分布及其逆变换在固定 Schwartz 半范数上的上盖均为 $C q^B$。两份在 $\xi=\pm e$ 的某共同开邻域中相合，逆变换分别支在相反的闭因果锥。

取实二阶 Gevrey 频窗 $\omega$，支在这一开邻域中，在所取中心 $\xi_*=\pm e$ 附近恒一，置 $v_q=\mathcal F^{-1}(\omega R_q^\pm)$。有
$$
                     \|v_q(y)\|\le C q^B e^{-c_2\sqrt{|y|}} .         \tag{2}
$$
这就是 07 [去磨光 (3)](../../20261211-ising-c4-07-radial-comparison/chart/hard.md)用固定 Gevrey 窗的版本。给定任意固定有限阶 $s$，对 $|\alpha|\le s$ 有 $|\partial^\alpha\check\omega(y)|\le C_s e^{-c_2\sqrt{|y|}}$，沿模最大的坐标分部 $k$ 次取 $k$ 为小常数乘 $\sqrt{|y|}$ 即得。$y$ 在未来半空间时，用过去锥一侧；过去半空间反之。在原分布的锥支撑上，$\check\omega(y-z)$ 的变量满足 $|y-z|\ge c(|y|+|z|)$。对原分布测试时可插入锥的一枚光滑扩大截断，只在 $|z|\le1$ 附近放宽距离常数。有限个权和导数用上述快降支付，得 (2)。

相对位置截断在此单位中即乘 $\chi(y/S)$，$S=q^\kappa$。在 $\omega R_q^\pm$ 上，比较截前、截后的 $\partial_{\xi,n}^j$ 在中心的值，以 (2) 得到上盖
$$
          C q^B\int_{|y|\ge c S}(C|y|)^j e^{-c_2\sqrt{|y|}}dy
              \le q^B C^{j+1}((j+3)!)^2 e^{-c_3\sqrt S}.             \tag{3}
$$
最后一步提走一半指数再令 $v=\sqrt{|y|}$ 积分。

## 频窗外与阶数费用

对 $(1-\omega)R_q^\pm$，未截断的中心值及所有导数为零。截断后的值由距中心有固定正距的分布作用在
$$
       (1-\omega(\xi))\, S^{3+j}
                         (\partial_n^j\widehat\chi)(S(\xi_*-\xi))
$$
上读取，这里略去固定 Fourier 常数，并只在原分布上乘一次 $1-\omega$。对 $|\alpha|$ 在任意固定有限段，
$$
      |\partial^\alpha\partial_n^j\widehat\chi(\eta)|
                         \le C_\alpha C^j e^{-c_4\sqrt{|\eta|}} .
$$
确实 $y^\alpha (n\cdot y)^j$ 在支撑及共同的复邻域上至多 $C_\alpha C^j$，Cauchy 给任意阶导数的阶乘上盖。与原 Gevrey 窗相乘，再用前节的 $k$ 次分部即可。因此本段费用至多
$$
             C q^B (C S)^j e^{-c_5\sqrt S}.                        \tag{4}
$$
固定阶半范数多付的 $S$ 幂已并入 $q^B$。

还原 $\partial_\lambda^j$ 多乘 $q^{-j}$，顶点稿 (5) 的系数模为 $q^{2j+2}/(2^{j+1} j!)$。两者与 (3)–(4) 中的幂、阶乘合计至多 $\exp(C(1+j)\log q)$。因 $j\le q^{\kappa/3}$，它是 $\exp(o(\sqrt S))$，得 (1) 第一行。两锥的常数校准对正阶没有影响，截后同样如此，因 $\chi$ 在原点恒一。

## 粗图和换回极点

在半径 $r\lesssim\rho$ 的二幂位置环上，顶点稿 (5) 的测试不含前系数时，将该环换到单位大小，任意预先固定阶 $k$ 的半范数至多
$$
                   C_k(C r)^j(1+j)^k(1+qr)^k .
$$
用顶点稿 (2)，另乘 $C r^3(1+L+r^{-1})^{3+\beta}$，对各环求和。因 $j-\beta\ge1-\beta>0$，总价至多 $C(C\rho)^j q^B(1+L)^B$，$B$ 可提高固定次数。还原前系数给 (1) 第二行。至于第三行，在 $D\le L$ 上用顶点稿 (7) 后的级数，令 $u=3L/q\le1/2$，则
$$
       \sum_{k\ge1}\binom{j+k}{k}u^k
              \le (j+1)u(1-u)^{-j-2}\le C^{j+1}L/q .
$$
外部积分的费用至多 $C^{j+1} L^{j+5/2}$，合并第一行即证。

**应用。** 对固定二阶 Gevrey 总平移窗，$D\ge cq$ 段上有 $e^{-c'\sqrt D}$。因此对 $j\le q^{\kappa/3}$，即使再乘 $\exp(C(1+j)\log q)$，(1) 的高带在每个固定能量图仍有指数小量。低带多项式合成时宜直接沿用第一行的输出位移。
