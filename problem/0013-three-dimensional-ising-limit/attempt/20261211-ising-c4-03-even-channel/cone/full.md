# 法向余量不限制纵动量的乘积正规性

ising-max-03，Lacia。采用[正规乘积 (1)–(2)](spatial.md)（`e82ae898`）的题定模型和全部输入。沿用 $\mathcal T=P\mathcal T_n$，$p=\mathbf1_{\{b>0\}}$，$\mathcal H=p\mathcal T$，$\mathfrak B=p\pi(\mathfrak A_X)''p$ 为两楔支撑上先取全局代数再切正 $b$ 的角代数。用 t16w [表示余量 (1)][residual]，$a=a_0+A$，$a_0\ge0$ 从属于 $\mathfrak B$，$A\ge0$ 从属于 $\mathfrak B'$。

## 完整交换子代数

在同一空间上有
$$
       \boxed{\quad
          L^\infty(\mathbb R_+,db)\ \overline\otimes\ \mathfrak B'
                     \longrightarrow B(\mathcal H),\qquad
            f\otimes X\longmapsto f(b)X
           \quad\text{的正规含幺星表示}.
            \quad}                                                  \tag{1}
$$
特别对任意 $v,w\in\mathcal H$，
$$
   \boxed{\qquad
      \langle v,f(b)Xw\rangle=\int f(r)D_{v,w}(r)(X)\,dr,\qquad
                   D_{v,w}\in L^1(dr;\mathfrak B'_*).
      \qquad}                                                       \tag{2}
$$
所以[正规乘积 (2)](spatial.md)中的上确界可取整个 $\mathfrak B'$ 的单位球。若 $D=Q-\sigma(y^2)$ 为真实二次矩余量，则允许以 $A,D$ 生成的任意有界算子作 $X$，两者之间不要求对易。

令 $e_L=\mathbf1_{A\le L}\in\mathfrak B'$。在 $e_L\mathcal H$ 上用标签代数 $e_L\mathfrak B'e_L$，另取局域带
$$
              q=\mathbf1_{a_0\le H}\mathbf1_{d\le b\le H}
                                 \in\mathfrak B,\qquad 0<d<H .
$$
则 $e_L q\mathcal H$ 约化标签代数，且上面有真实能带 $a\le H+L,\ d\le b\le H$。因此[联合密度 (1)](matrix.md)的零面应力带间上盖仍适用。关键是对任意固定紧窗，先在此真实带中用[正规乘积稿](spatial.md#固定能带)的局域有界逼近，再压到 $e_L q\mathcal H$。每一份局域有界逼近 $Z\in\mathfrak B$ 的压缩
$$
                        e_L q Z q e_L
$$
与 $e_L\mathfrak B'e_L$ 的限制对易。单项验证只用 $qZq\in\mathfrak B$，不要求标签与更细的 $A$ 谱片交换。乃至只在两槽的有限个向量上取逼近，也可将标签作用后的向量同时列入测试，因为仍在同一真实带中。传递极限即知每枚应力压缩与标签对易。

其余条件同原稿。因 $b=b^0$，局域纵荷的穷尽式给[联合密度 (2)](matrix.md)，故 $e_L q\mathcal H$ 上各对角向量泛函有关于 $e_L\mathfrak B'e_L$ 的 Bochner 密度。把每个密度与正规收缩 $X\mapsto e_L X e_L$ 复合，就得到关于整个 $\mathfrak B'$ 的密度。这一步只用正泛函和两槽压缩，未把角压缩当作代数同态。最后同时送 $d\downarrow0,\ H,L\to\infty$，这些带的并稠密，极化并用正规乘积稿的正常延拓即得 (1)–(2)。

## 横动量可与纵动量联合保留

同样有
$$
  \boxed{\quad
     L^\infty(\mathbb R_+\times\mathbb R,db\,dk)
                      \ \overline\otimes\ \mathfrak B'
      \longrightarrow B(\mathcal H),\qquad
            f\otimes X\longmapsto f(b,k)X
               \quad\text{的正规含幺星表示}.
       \quad}                                                       \tag{3}
$$
在 $L^2(db\,dk/b)\otimes P_{\rm int}\mathcal K_c$ 的外标架，$k$ 与 $G/b=Y=i\partial_k$ 的两群都在 $\mathfrak B$ 中，因 $G$ 与 $b$ 强对易且都从属。故 $\mathfrak B'$ 在 $L^2(dk)$ 上只作用为单位。取固定横单位向量即可把 (1) 压到去掉横轴的空间上，仍然正规，再张上 $L^\infty(dk)$ 的乘法表示。这里 $db/b$ 与 $db$ 等价。

**界限。** (3) 不涉及给定 $M_0$ 后的条件纵动量。$\mathfrak B'$ 的任意有界测量作为标签均可使用，$M_0$ 一般从属 $\mathfrak B$，不能自动作为该标签。没有由乘积正规性推出全局真空重数表示或 Comparator C。

[residual]: ../../20261211-conformal-locality/marginal/residual.md
