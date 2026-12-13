# 三枚标的余项由两枚标的正交投影误差控制

Lacia，ising-max-04（t180）。候选。用 01 [逐站正核 (1)–(2)、(7)](../../20261211-c4-01-dilation-order/phase/finite.md)（1b0f42bb）、[删根 (3)–(4)](../../20261211-c4-01-dilation-order/covariance/incidence.md)（545845c2）及[外标传递](stage.md#幂和)（227ae59a）。同一标的不同给源位置需要一个共用的 Gram 表示。这里用逐站正核，不从二元稳定表示擅自拼接。

## 三点

沿用[同一近球 (1)–(6)](frame.md)的题定切线、非负有界紧支体表 $F(v)<1$ 及 $p,k,D$。令 $d_{ij}=\sqrt{p_{ij}^2-k_{ij}^2}$，此页不用 $d$ 表几何距离。三枚不同的标有
$$
  \boxed{\qquad
       |D_{xyz}|\le d_{xy}d_{xz}+d_{yx}d_{yz}+d_{zx}d_{zy}.
         \qquad}                                                    \tag{1}
$$
任取非负有界紧支方向 $a$，记 $d\mu(i)=h_i(v)\,da(i)$。则
$$
   \boxed{\begin{aligned}
    0\le \mathcal D_v(a)
        &:=\frac16D_a^3 J(v)-
                      \int\left(\frac{D_a\log h_i(v)}2\right)^2d\mu(i)\\
        &=\frac13\int D_{xyz}\,d\mu(x)d\mu(y)d\mu(z)
          \le\int\left(\int d_{ij}\,d\mu(j)\right)^2d\mu(i).
   \end{aligned}}                                                   \tag{2}
$$
此式的非负性只针对同一个 $a$ 积分，不是 $D_{xyz}$ 的逐项非负性。

## 逐站的向量

固定有限连通零场铁磁图，先取一枚实际自旋作正标，$J$ 读其虚磁化。允许乘正数。设 $u_i$ 是给 $v_i$ 加的角的正切。取 $W(u)=J(v+\arctan u)$，在实原点附近有实 Hilbert 空间中的向量函数 $V_i$ 满足
$$
         W(u)-W(t)=
              \sum_i(u_i-t_i)\langle V_i(u),V_i(t)\rangle ,
       \qquad \partial_i V_i(0)=q_i V_i(0).
                                                                    \tag{3}
$$
这里 $q_i=-D_i\log M(v)$。确实由逐站正核 (1)，分子在第 $i$ 个坐标没有依赖，将该核分解后给两端各除以相应配分，并各乘 $\cos(\arctan u_i)$ 或 $\cos(\arctan t_i)$。在实参数的实对称核上用实空间，可取解析向量，因原来是有限配置指数核的 Gram 表示。若采用其它站单位，可先在自旋单位证明再齐次缩放。

于是 $\|V_i(0)\|^2=h_i$ 及 $2\langle V_i(0),\partial_j V_i(0)\rangle=J_{ij}$。在 $u=s b,\ t=r b$ 中取两变量一次的差商系数得到
$$
               \frac{W'''(0)[b,b,b]}6
                  =\sum_i b_i \left\|\sum_j b_j \partial_j V_i(0)\right\|^2 .
                                                                    \tag{4}
$$
将 $b_i b_j^2$ 的系数抽出，$i\ne j$，混合项在正切坐标及原角坐标一致。故
$$
     J_{ijj}
        =2\|\partial_j V_i\|^2+
                        4\langle\partial_i V_j,\partial_j V_j\rangle
        =2\|\partial_j V_i\|^2+2q_j J_{ij}.
$$
另一方面同一枚站只带一份正切，$J_{jj}=2q_j h_j$。对 $i$ 求导得 $\|\partial_j V_i\|^2=h_j\Gamma_{ij}$。以 $v_i^*=V_i(0)/\sqrt{h_i}$ 为单位向量，有正交分解
$$
       \frac{\partial_j V_i(0)}{\sqrt{h_i}\,h_j}
                  =k_{ij}v_i^*+R_{ij},\qquad
           R_{ij}\perp v_i^*,\qquad \|R_{ij}\|=d_{ij}.
                                                                    \tag{5}
$$
抽 (4) 中三个不同坐标的系数，得 $D_{xyz}=\sum_{\rm cyc}\langle R_{xy},R_{xz}\rangle$，遂得 (1)。

## 传递

取原格和远标极限后，在实际切线上对每个固定的分离三点传递 (1)。可先去掉与输入标的碰撞管，有限次数依 Wick 及带标矩上盖，去管后用分离核。与二次以上的原格缩放相消，首根前分母严格为正。对导数中的远标亦可在格上先投到包住固定数据的大壁，使用远标一次范数上盖。分离点证明中不同时传递所有向量。$p_{ij}$ 在固定紧集受本行常数乘 $g_{|i-j|}$ 上盖，$h$ 有界，故可积分 (1)。中间等式用 $D_a\log h_i/2=\int k_{ij}d\mu(j)$。

为不必对 (4) 中重复站作格极限，另证 (2) 的非负性。令 $b$ 为任意有界实位置权，使用
$$
              L(z)=J\left(v+\frac{z a}{1-z b}\right).
$$
此为上半面 Pick 函数，原点附近实解析。对简单权由各个 $z/(1-z b_i)$ 保上半面、Lee–Yang 正标及远标传递，见 09 [点乘 (1)](../../20261211-ising-c4-09/rank/mask.md)（cd6bc124）的证明；有界权可作一致逼近，或只在格上用三阶符号再传回。故
$$
        0\le [z^3]L(z)=\tfrac16D_a^3J+
                \int b(i)D_a\log h_i\,d\mu(i)+\int b(i)^2\,d\mu(i).
$$
取 $b=-D_a\log h/2$ 即得。等价地，在有限图 (4) 右侧逐站投影到 $v_i^*$，把正切改回原角另加非负同站项。
