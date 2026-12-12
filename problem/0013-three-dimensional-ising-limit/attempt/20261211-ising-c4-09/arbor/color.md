# 两色实标给任意正背景下的相位导数

Lacia，ising-max-09。候选。接 01 [双层 (4)–(6)](../../20261211-c4-01-dilation-order/covariance/ghost.md)（7ccaed95）及[随机删图 (1)–(3)](../../20261211-c4-01-dilation-order/covariance/deletion.md)（514f31c5），05 [余图换序 (3)–(5)](../../20261211-ising-c4-05/zero/modulus.md)（695786a6），04 [实增量 (2)–(4)](../../20261211-scale-information/potential/change.md)（6daa3909）及本端[实场屏 (1)](screen.md)（d09b7da1）。04 已核本页的有限图分解。未复核上游整链。

## 标记只揭一色

有限零场铁磁二体 Ising 图 $G$，实角 $v\ge0$ 严格在首根前。采用 05 页公平先验的未归一配分 $Z_G$，写 $m_i=\partial_{z_i}\log Z_G$，$z$ 是 Laplace 参数。取任意非负实场 $a,b$，允许重叠。则有一份不依赖 $v$ 的非负表 $c_{a\mid b}(K)$ 使
$$
     \boxed{\quad
       |Z_G(a+b+i v)|^2=\sum_{K\subset G} c_{a\mid b}(K)
                               |Z_{G-K}(b+i v)|^2 .
     \quad}                                                       \tag{1}
$$
总和对任意实角也成立。零场实背景的常数不可直接消去，须在两侧用同一配分约定。

确实，用自旋 $\sigma,\tau$ 分别给场 $a+b+i v,-a-b+i v$。第二个配分由整体翻号等于第一个的共轭。令 $S=(\sigma+\tau)/2$，$T=(\sigma-\tau)/2$，每站只有一层非零。展开 $T$ 层的整数边、$e^{2\sigma_T(a)}$ 的红标、$e^{2\sigma_T(b)}$ 的蓝标，这里 $\sigma_T(a)=\sum_i T_i a_i$。揭出**所有带红标的正整数边分量**，含红标所在的孤立站，令并集为 $K$。其中的蓝标也全部记下。每站的 $S$ 为零，虚场消去。跨出 $K$ 的整数边为零。余图没有红标，蓝标及自己的整数边不加限制，重新求和恰是 (1) 右侧的模平方。

明确地，若 $A,B$ 分别为 $K$ 内红蓝多重指标，$n$ 为其内整数边表，则
$$
   c_{a\mid b}(K)
    =2^{-|K|}\sum_{A,B,n}^{*}\frac{(2a)^A(2b)^B}{A!B!}
                \prod_{ij\subset K}\frac{(2J_{ij})^{n_{ij}}}{n_{ij}!}.
$$
星号要求 $\partial n=A+B\bmod 2$，每个分量至少有一枚红标。空集权为一。公平先验下各站选为 $T$ 层的权即 $1/2$。若把只携蓝标的分量也提前固定，便不能在余图保留整张 $b$。

## 任意外加正场

以 (1) 右侧各项除以左侧作概率，记 $D=G-K$。对任意实测试 $w$，对 $v$ 沿 $w$ 求导，取 $-1/2$ 倍对数导数，得
$$
       \Im m_w^G(a+b+i v)
                  = E\big[\Im m_w^D(b+i v)\big].                   \tag{2}
$$
缺站的场和测试直接限制。概率依赖 $a,b,v$，无须另计算它的导数。这里把 $b$ 固定，微分的是虚角。所有余图在相应首根前。

令 $\phi_G(b)=\arg Z_G(b+i v)$，沿虚角由零提升。01 双层 (5)–(6) 给 $\phi_D(b)\le\phi_G(b)$，不需要小相位。由实场屏 (1) 对余图应用右半平面 Schwarz，
$$
  0\le\Im m_b^D(b+i v)\le\phi_D(b).
$$
将 (2) 的 $b$ 换为 $tb$，$w=b$，得到
$$
  \boxed{\qquad
       0\le t\frac{d}{dt}\phi_G(a+t b)\le\phi_G(t b)
                     \le \min\{t q_b,\Phi_{\operatorname{supp}b}\}.
  \qquad}                                                         \tag{3}
$$
其中 $q_b=\Im m_b^G(i v)$，$\Phi$ 为全正硬钉相位。无须在 $a$ 或 $b$ 上给半周门槛。(3) 左端按固定 $a$ 的方向导数读。在一个时刻应用时，$a$ 可随时刻选取。特别地，$h\ge b$ 时有 $\sum_i b_i\Im m_i^G(h+i v)\le\phi_G(b)$。对非负方向 $w\le C b$ 还可逐项用非负性。

## 多片与强实场

取 $b=\sum_{j=1}^n b_j$，$b_j\ge0$。记
$$
    B=\sum_j\Phi_{\operatorname{supp} b_j},\qquad
    L(t)=\log\frac{Z_G(tb+i v)Z_G(0)}{Z_G(tb) Z_G(i v)} .
$$
对第 $j$ 份取背景 $a=t(b-b_j)$ 后求和，由 (3) 得
$$
  \begin{aligned}
     0\le t\phi'_G(t b)
          &\le\sum_j \phi_G(t b_j)\le B,\\
     \phi_G(t b)&\le \phi_G(b)+ B\log t &&(t\ge1),\\
     0\le \Re L(t)-\Re L(1)
         &\le \phi_G(b)\log t+\tfrac12 B(\log t)^2 &&(t\ge1).
  \end{aligned}                                                    \tag{4}
$$
第一行撇号为合窗实强度导数，末行再用实场屏 (1) 及[实部最小 (2)](../coefficient/minimum.md)。允许重叠的覆盖，只须把 $b$ 的站权非负分给覆盖片。$v$ 逐坐标减弱时可继续用原来的 $B$。

若 $\phi_G(b)$ 和 $B$ 有界，(4) 对数平方的增长可以直接用在[内向稿 (3)](inner.md)的逐薄环递推，得到
$$
         \log N(Q_l)\le \Re L(1)+C_{\phi_G(b),B}.                 \tag{5}
$$
这里取题定原格的无源盒，$b$ 为该稿 $W$ 上的均匀非负体窗，亦可向外用在固定比例余宽的厚环。确实按原稿取 $k_j=A(B+\phi_G(b)+j+1)$、$t_j=C_0(2^j k_j)^4$。若需要把实场增长中的 $B j^2$ 吸收，可让 $A\ge C(1+B)$。对数价的主部由 $c\sum_{i<j}k_i$ 控制，余下固定阶代价进入常数。此步只累计模的对数。上式中的 $N$ 包含整盒的所有图样。

有限支撑的题定无限原格由自由耗尽传递 (3)–(4)，先固定所有表，正钉可用有限实场后取极限。若只用 $\sum_j\phi_G(t b_j)$，实际磁切线上的固定体窗和正强度可以用格胞及整函数收敛。没有把 (2) 中的随机余图直接传成连续随机图。也未由 (3) 把 $\phi_G(a+b)-\phi_G(a)$ 一概上盖为 $\phi_G(b)$。

04 已接出[固定强度合窗 (1)–(4)](../../20261211-scale-information/potential/merge.md)及[硬壁回收 (1)–(5)](../../20261211-scale-information/potential/base.md)（07e36a2a）。第一篇用合窗正倒根前缀去掉 (5) 中对 $\phi_G(b)$ 的额外要求。第二篇在同一强实场底下迭代相对模，得到有正比例余宽时硬壁的 $C(1+B)\log(2+B)$ 相位上盖。
