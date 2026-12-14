# 正壁 Casimir 压力的两个原格差分和真实尺度方程

## 1　结论

取[双壁核](dslab.md)、[单层系数](dshape.md)及其全部候选输入。不加附加场的题定无限原格真空中，以 $A_j$ 代表一片水平格方形 $A$ 在第 $j$ 层的全部自旋等于正一的事件。定义每格面积的吸引相互作用
$$
           I(n)=\lim_{A\uparrow\mathbb Z^2}
             \frac{1}{|A|}\log\frac{\Pr(A_0,A_n)}
                                        {\Pr(A_0)\Pr(A_n)} .
$$
采用吸引为正的号，已除去两片各自的表面项。$\nabla I(n)=I(n-1)-I(n)$。对 $n$ 充分大，
$$
        I(n)\asymp n^{-2},\qquad \nabla I(n)\asymp n^{-3},
             \qquad \nabla^2 I(n)\asymp n^{-4}.                     \tag{1}
$$
更强地，沿任一实现体磁切线 $X$ 的原格列，$n/R\to s>0$，有
$$
  \boxed{\begin{split}
          R^4\nabla^2 I(n)&\to B_X^{\rm slab}(s)=\int J_X(s,x)d^2x,\\
          R^3\nabla I(n)&\to \int_s^\infty B_X^{\rm slab}(u)\,du,\\
          R^2 I(n)&\to \mathcal I_X(s)
                   =\int_s^\infty(u-s) B_X^{\rm slab}(u)\,du .
        \end{split}}                                               \tag{2}
$$
纸面候选。特别临界 Casimir 压力不用另外选取板的归一化或子列。第二差分读出的正是**同一对原格单站位移**，不是两个强场下未识别的复合块。

## 2　配分的分层恒等式

任意固定有限个平行格层上同时全正的对数概率除以面积有极限。可按层、层内按字典序逐站展开。给定已有正针，每站全正条件概率在 $[1/2,1]$ 内。固定过往半平面截到半径 $L$，[任意背景赔率](fielddisk.md)给每个远离边缘的站一致趋零的误差，边缘面积占比趋零。故极限正是每层在此前所有完整层已钉正、本层字典序之前全正时，原点条件概率对数之和。对有两堵完整正壁的膜内逐层同样成立。完整层会截断此前各整层的作用，故层高 $t_0<\cdots<t_k$ 的结果为
$$
              (k+1)p+\sum_{j=1}^k I(t_j-t_{j-1}),
$$
$p$ 是单层的每格面积对数概率。换层的展开顺序不改这个极限。先取第 $0,n$ 层，再取 $1,n-1$ 层，于是
$$
  \nabla^2 I(n)=\lim_{A\uparrow\mathbb Z^2}
       |A|^{-1}\log
           \frac{\Pr_n(A_1,A_{n-1})}{\Pr_n(A_1)\Pr_n(A_{n-1})}.      \tag{3}
$$
确实对四层、两组三层和两层用容斥后只剩 $I(n-2)-2I(n-1)+I(n)$。$\Pr_n$ 为完整双正壁的真膜律。另有 $0\le I(n)\le C n^{-2}$，下侧由 FKG，上侧将一片切成直径 $\le n/4$ 的小片，依次给定各片后与另一完整片用固定缓冲实场赔率，对数代价每片至多常数。故 $I(n)\to0$。

## 3　从逐站展开中消掉任意远的先前针

(3) 的分子分母各按两层分别作离散望远镜。对格站 $i$ 在下内层、$j$ 在上内层，$S$ 为各层中各自早于 $i,j$ 的站全正，单对费用恰为
$$
    l_n(i,j;S)=
         \log\frac{P_S(i+,j+)}{P_S(i+)P_S(j+)}
        =\log\left(1+\frac{\Gamma_S(\sigma_i,\sigma_j)}
                                  {(1+m_i)(1+m_j)}\right).
$$
这里用膜内条件律及其均值。这是两份**独立次序**的双重差分。各自取同向水平字典序。由[双壁 (1)](dslab.md)
$$
               0\le l_n(i,j;S)\le C n^{-6} e^{-c|i_\parallel-j_\parallel|/n}.
                                                                    \tag{4}
$$
先固定 $n$，边缘比例和截断尾消失，对固定水平差按有限针穷尽，故
$$
                  \nabla^2 I(n)=\sum_{v\in\mathbb Z^2}l_n(i,j;S_\infty),
         \qquad i=(0,1),\ j=(v,n-1).
$$
$S_\infty$ 在两层各取整个过往半面。

现定 $|v|\le A n$，从两端的过往分别只留距本根不超过 $L$ 的针，记 $S_L$。则
$$
           |l_n(i,j;S_\infty)-l_n(i,j;S_L)|
                        \le C_A n^{-6}/L,\qquad 2\le L\le n/16 .    \tag{5}
$$
为证，考察再加一根 $k$ 的变化。均值改变量就是与 $\sigma_k$ 的协方差除以 $1+m_k$。两点协方差改变量则为
$$
     \frac{\kappa_3(\sigma_i,\sigma_j,\sigma_k)}{1+m_k}
              -\frac{\Gamma_S(\sigma_i,\sigma_k)\Gamma_S(\sigma_j,\sigma_k)}
                            {(1+m_k)^2}.
$$
$\kappa_3$ 表当前条件律下的三阶累积量。分母都有正下盖。设 $k$ 与同侧根相距 $d$。若 $L<d<n/8$，三次项至多 $C d^{-3}n^{-6}$。先把同侧两个中心化根各向半径 $d/8$ 预测，模各付 $C d^{-3}$，异侧根向半径 $n/8$ 预测付 $C n^{-3}$，同侧预测乘积再向半径可比 $n$ 的壁作中心化预测付 $C(d/n)^3$。当 $n/8\le d\le C_A' n$，三个投影各付 $C n^{-3}$。

若 $d\gg (A+1)n$，先在各自半径 $c n$ 投影，模乘积 $O(n^{-9})$，再用[膜指数赔率](dslab.md)于第三个与相距 $O_A(n)$ 的前两个投影之并，故另付 $C_A e^{-cd/n}$。上述局部投影都可在额外正针下使用[正壁 (1)](dlwall.md)。两点乘积项、分母变化乘原协方差项更小，同端两点在 $d\le n$ 时用两端各付 $C d^{-3}$，在 $d\gg n$ 用膜预测。按二幂档求和，每档 $O(d^2)$ 根，得 (5)。

## 4　固定局部字典序的双端定标

固定 $L$。把下端局部过往全正、过往连同本根全正的指示，分别按**单正壁**概率除，记 $U_0,U_1$。上端用镜像 $V_0,V_1$。各自一次矩一，虽有很大的上确界，以下只对固定 $L$ 用。由[单层系数第 3–4 节](dshape.md)
$$
                         L_{\rm wall}(U_1-U_0)=b_1(L)\to\kappa
$$
上端相同，$L_{\rm wall}$ 为该处的线性泛函。对 $\epsilon,\eta=0,1$，先将两端预测到半径 $n/8$ 的相对半盒壁。给出壁时半盒内同单壁核，由[秩一 (1)](drank.md)
$$
        E_n[U_\epsilon\mid\Sigma_-]
           =1+L_{\rm wall}(U_\epsilon)
                 E_n[\rho^-_0-E_+\rho_0\mid\Sigma_-]
                             + O_L(n^{-3-\gamma})
$$
于每一图样一致，$E_+$ 表单正壁。主增量 $O_L(n^{-3})$。另一端同理。因此
$$
    \log\frac{E_n[U_\epsilon V_\eta]}
                   {E_n U_\epsilon\,E_n V_\eta}
        =L_{\rm wall}(U_\epsilon)L_{\rm wall}(V_\eta)
                      \Gamma_n(\rho^-_0,\rho^+_v)
                        +O_L(n^{-6-\min(\gamma,3)}).
$$
对两下标各取一次差，左侧就是 $l_n(i,j;S_L)$。结合 (5)，先 $n\to\infty$ 后 $L\to\infty$，得
$$
       \sup_{|v|\le An} n^6\left|l_n(i,j;S_\infty)
                       -\kappa^2\Gamma_n(\rho^-_0,\rho^+_v)\right|\to0 .
                                                                    \tag{6}
$$
由 (4)、[双壁 (1)–(2)](dslab.md)求和得 (1) 的二差分及 (2) 首行。又 $I(n)$ 趋零，从无穷回求两次离散原函数即得余下全部结论。局部一致性由任意 $n/R\to s$ 的量词给出。

## 5　尺度方向究竟还差什么

定义实际切线集上的连续量 $P(X)=\mathcal I_X(1)$，$B(X)=B_X^{\rm slab}(1)$。以 $\partial$ 表 $\sigma_t$ 沿长度放大 $e^t$ 的导数，则
$$
 \boxed{\qquad
      (\partial-3)(\partial-2)P=B,\qquad
      P(X)=\int_0^\infty(e^{-2t}-e^{-3t})B(\sigma_t X)\,dt .
       \qquad}                                                     \tag{7}
$$
由 (2) 和尺度律 $P(\sigma_t X)=e^{2t}\mathcal I_X(e^t)$ 直接得到。故 $B$ 并非原格没有尺度原函数的裸正量。真正须比较的是
$$
         \partial P(X)=\int_1^\infty (u-2)B_X^{\rm slab}(u)\,du .
                                                                    \tag{8}
$$
两边均是原格正响应，但权在两倍膜宽处变号。在固定端 $B=6P$，恰好平衡。单靠 (1)、(2) 的正性不能判定 (8) 的符号，例如抽象地代 $B_X^{\rm slab}(s)=s^{-4}(1+\epsilon\cos\log s)$，两次倒积分仍为正并满足全部大小界，(8) 沿伸缩却有两种符号。此函数只测试积分不等式，未声称来自任何 Ising 模型。特别不宜将格层间吸引直接解释为无量纲 RG 单调性。
