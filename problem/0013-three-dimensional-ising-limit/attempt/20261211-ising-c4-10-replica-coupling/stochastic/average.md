# 对弱极限作协变平均，保留一份长度等距

采用[磁投影](magnetic.md)的同半径假设和全部候选物理输入，另用本端[带边估计 (1)](../orbit/anchor.md)、[径向式 (1)](../extension/radial.md)、02 [单位换元 (2)](../../20261211-ising-c4-02-entropy/balance/ward.md)及[共同磁波](../../20261211-ising-c4-02-entropy/scalar.md)的直积分口径。取支持于同半径假设成立、同一二点幂 $d$ 的紧不变集上的任一伸缩不变概率 $\pi$。由于每条二点都已是该纯幂，这也属于 02 的磁权概率。下文只在这份直积分中选波，不要求逐切线的倾斜首态强收敛。

## 加权选择

沿 t16v [倾斜首态](../../20261211-tangent-uniqueness/shell/ground/tilt.md)的记号，
$$
         \epsilon=e^{-t},\quad r=\sqrt2\cosh t,\quad
           \ell=\sqrt2\sinh t,\qquad
        z_{\epsilon,X}=U_\epsilon e^{\ell P}w_{r,X}.
$$
以 $c(X)$ 表带边稿的连续实幅度。设
$$
       q=\int c(X)^2 d\pi(X),\qquad
       z_N(X)=\frac1N\int_N^{2N}
              c(X_{[r]}) z_{\epsilon,X}\,dt,\qquad
           X_{[r]}=\sigma_{\log r}X .
$$
这些是有界二次截面。对固定正参数，首态截面由首态强连续，平移的有界截断由物理谱，实推进由楔表示的可测分解给出。去掉虚移的动量截断用同半径的精确范数。故可先用有限求积或作弱可测积分。取 $z_N$ 在直积分中的任一弱聚点 $z$，则
$$
                   z(b,k)=e^{-b-k^2/(2b)} b^\delta v(b) ,
                         \qquad \delta=(d-1)/2 .
$$
这里 $v$ 为整个内部直积分中的向量。它满足 t16v 的热半群方程，并且
$$
 \boxed{\qquad
     \langle I1,v(b)\rangle=C_0 q,\qquad
     \|v(b)\|^2\le q H_0 b^{-\delta},
         \qquad \|Mv(b)\|^2\le q\delta H_0 b^{1-\delta}.
       \qquad}                                                     \tag{1}
$$

说明几个取限细节。将取弱极限的一列换成尾部凸组合使其强收敛，再取子列使几乎处处纤维强收敛，必要时同时对 $c(X_{[r]})^2$ 的区间平均取弱极限及同一尾凸组合。记后者的纤维极限为 $q_X$，故 $\int q_X d\pi=q$。在每一这样的纤维上，极限属于所有单个带权向量的尾闭凸包。对有界列，任一弱连续线性泛函的上极限由某个弱聚点达到，故这些闭凸包之交包含于所有带权弱聚点的闭凸包。可将标量 $c(X_{[r]})^2$ 同时作为一个直和坐标。每个原聚点的两条极限方程都是 t16v [倾斜稿 (3)](../../20261211-tangent-uniqueness/shell/ground/tilt.md)的齐次式。测试域上的式子在一致的 $A,Q$ 半图界下保留于闭凸包，故极限仍满足它们。两条逐带上盖对追加的标量是线性的右端，左端为半连续凸二次型，由[径向稿 (3)](../extension/radial.md)的传递得相同上盖，右端乘 $q_X$。点配对在带边稿的共同图上连续。按长度换元，
$$
        \langle\xi_X(0), z_{\epsilon,X}\rangle
              =2^{-d/2}\Phi_{X_{[r]}}(t)
              =2^{-d/2}(c(X_{[r]})+o(1)).
$$
故带权后极限点配对为 $2^{-d/2}q_X$。用 t16v [单点定标 (3)](../../20261211-tangent-uniqueness/shell/ground/anchor.md)给每纤维的第一项，再积分即得 (1)。整个论证未对 $z_{\epsilon,X}$ 假设强紧性。

## 同时换元

令 $\mathcal S_L$ 为从 $X_{[L]}$ 到 $X$ 的整态单位换元。以 $\mathcal V_L$ 表内部坐标的相应酉，已包含对底空间 $X$ 的平移。于整个直积分上，
$$
  (\mathcal S_L z)(b,k)=L^{1/2}\mathcal V_L z(Lb,Lk),\qquad
                 \mathcal V_L\Lambda\mathcal V_L^*=\Lambda/L .
$$
取 $L>1$。设 $r'=Lr$，$\ell'=\sqrt{r'^2-2}$，选 $\epsilon'$ 使 $r',\ell'$ 仍按首式计算。于是
$$
     \epsilon/\epsilon'\to L,\quad
       (\ell'-L\ell)/(\sqrt2\epsilon')\to L^2-1,\quad
     -\log\epsilon'=t+\log L+O_L(e^{-2t})
$$
且末式的导数为 $1+O_L(e^{-2t})$。按首态换元 $w_r\mapsto L^{d/2}w_{Lr}$，得
$$
 \mathcal S_L z_{\epsilon}
      =L^{d/2} U_{\epsilon/\epsilon'}
            \exp\left[-\frac{\ell'-L\ell}{\sqrt2\epsilon'}
                               (b-\epsilon'^2a)\right] z_{\epsilon'}.
$$
本式逐纤维使用，$a=(M^2+k^2)/(2b)$。权也恰换成 $c(X_{[r']})$。在 $b-\epsilon'^2a\ge0$ 上乘子有界，随 $\epsilon'\to0$ 的强极限为 $e^{-(L^2-1)b}$。负部用推进前 $P<0$ 的投影估计，改变虚移后的范数至多 $\|w_{r'}\|=(2r')^{-d/2}$，同样的上盖也适用于未改虚移的负部。因此可在给定测试的弱配对中取极限。区间的有限平移与上述微小 Jacobian 改动在 $N$ 平均下为 $o(1)$。取 $U_L f(b,k)=f(b/L,k)$，得到
$$
         \mathcal S_L z=L^{d/2} U_L e^{-(L^2-1)b}z,\qquad
         \mathcal V_L v(b)= L^{-\delta}v(b/L^2).                   \tag{2}
$$
后式代入光向表达式即得。$b$ 用热半群强连续去掉零测例外，$L<1$ 用逆换元。

## 共同等距与实际质量型

由 (2) 存在常数 $\omega$ 使
$$
                 \|v(b)\|^2=\omega H_0 b^{-\delta}.
$$
如同[径向稿末节](../extension/radial.md#强极限给出的第二份等距嵌入)，对 $f_b(R)=e^{-bR^2/2}$ 先定义 $W f_b=v(b)$。热半群式给全部交叉内积，故延成满足 $W^*W=\omega I$ 的有界映射。长度平方的谱测度由 Laplace 唯一性确定，径向稿的质量型证明只用热半群与 (1) 的两端上盖，可直接应用于这个 $v$。于是
$$
 \boxed{\quad
   \Lambda W=W R,\qquad
   \mathcal V_L W f=W\big[L^{-\delta} f(\,\cdot\,/L)\big],\qquad
                  \|MWf\|^2=\omega\int |f'|^2d\rho .
     \quad}                                                        \tag{3}
$$
最后一式先取有限 Gaussian 组合，再按[共同磁波的径向型域](../extension/line.md#共线后的质量型收缩包括近零常数)闭包。由 (1) 及 t16v [单点定标 (5)](../../20261211-tangent-uniqueness/shell/ground/anchor.md)得
$$
                      q^2\le\omega\le q .
$$
确实 $W\mathbf1_{[0,S]}$ 向 $L_0 L^2([0,S],\rho)$ 的投影恰为 $q L_0\mathbf1_{[0,S]}$，$L_0=I\mathcal B^*$ 表共同磁长度嵌入。若 $c$ 几乎处处为零，本构造的 $W$ 也为零。这一点不从普通范数守恒中排除。
