# 为六邻站的奇偶判断准备一个临界温度上盖

采用题定三维最近邻零场 Ising，作用为 $\beta\sum_{\{x,y\}}\sigma_x\sigma_y$，边只计一次。只用严格低于临界逆温时唯一和二点趋零。下面所需的粗界为
$$
            \boxed{\qquad
               \beta_c<27/100<\tfrac12\operatorname{arctanh}(1/2).
                    \qquad}                                          \tag{1}
$$
给出归一常数的核对，以便[奇偶表](bit.md)不依赖临界数值拟合。

## 红外界

在边长偶数的三维周期盒上令
$$
        Z(h)=\sum_\sigma \exp\left(
              -\tfrac\beta2\sum_{\{x,y\}}
              (\sigma_x-h_x-\sigma_y+h_y)^2\right).
$$
$Z(h)\le Z(0)$。确实，沿任一坐标键中镜将盒分为两半。对跨镜耦合用 $\exp[-\beta(a-b)^2/2]$ 为正定核，Cauchy 给 $Z(h)^2\le Z(h_+)Z(h_-)$，两项分别把一半的 $h$ 镜到另一半。最大值存在，因为可固定一点为零，$h$ 无界时有一条边差无界，最大边差控制每份指数。取最大化者中非零边差数最少的一份。若有一条非零差边，将它放在跨镜处。两份镜像均达最大，非零差数之和却小于原数两倍，矛盾。

写 $\lambda(k)=2\sum_{i=1}^3(1-\cos k_i)$。在零处二阶微分，再取单一非零 Fourier 模，得周期二点谱 $\widehat G(k)\le1/(\beta\lambda(k))$，其中 $\widehat G(0)$ 为全盒行和。取固定 $0<\beta<\beta_c$，$\widehat G(0)/|\Lambda|$ 趋零。可将总平均写成任一固定小盒平均在全部平移上的平均，Jensen 上盖其方差，再用局部唯一极限及二点趋零放大小盒。其它频率的上盖为原点可积二次奇性，Riemann 求和时半径 $\delta$ 内非零格频总贡献至多 $C\delta$。由 $G(0)=1$ 得
$$
          \beta\le \int_{[-\pi,\pi]^3}\frac{d^3k}{(2\pi)^3\lambda(k)} .
$$
送 $\beta\uparrow\beta_c$。

## 只用有理数计算

令 $s=(\cos k_1+\cos k_2+\cos k_3)/3$，期望按均匀 $k$。分布对称，右端为 $\frac16\sum_{n\ge0}E s^{2n}$。展开余弦或数长度 $2n$ 的回原点路，得
$$
     E s^{2n}=36^{-n}{2n\choose n}
                      \sum_{j=0}^n {n\choose j}^2{2j\choose j}.
$$
在 $s>0$ 处由 $1-\cos x\ge2x^2/\pi^2$，
$$
       E s^{2n}\le 2\left(\frac{\sqrt{3\pi}}{4\sqrt n}\right)^3
                                  < n^{-3/2}\qquad(n\ge1).
$$
首个不等式把高斯积分延至全空间，后一个可取 $\pi<22/7$。按[整数核算](infrared.py)，$0\le n\le225$ 的和小于 $1.486$，后续至多 $2/15$，合计除以六小于 $0.27$。另一边把 $\operatorname{arctanh}(1/2)$ 的正级数留前三项即可。
