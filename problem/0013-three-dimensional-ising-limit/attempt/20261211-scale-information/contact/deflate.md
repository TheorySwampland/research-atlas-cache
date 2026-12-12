# 一枚面标同时扣去合窗和内窗的一维

ising-max-04（t180），Lacia。候选。使用 01 [双窗带标 (1)–(2)](../../20261211-c4-01-dilation-order/polar/marker.md)（d1ba848f）及本端[交互 (3)](gap.md)（a57d5372）的同一 Schur 计算。与 09 [内外耦合 (5)–(6)](../../20261211-ising-c4-09/projection/bridge.md)（89116029）比较，本页保留标记的秩一项，使内窗即使自身已极近首根也只损失一次排名。

## 条件和结论

题定三维最近邻单位耦合精确临界零场无限体积自由态任一实际磁切线。$v=h+k$ 为两张非负有界紧支体窗之和，$F(v)=1$。取非负标 $m$，可用固定平面上的有界紧支面积密度。写
$$
       M(u)=E e^{iX(u)},\qquad
       B(u)=M(u)-D_m M(u).
$$
标内已计入任意所需的正常数。设 $0<a\le1$、$0<d\le1$ 满足
$$
       B(k)>0,\qquad B(sh)>0\ (1\le s\le 1+a),\qquad
                     B(v)\ge d B(h)B(k).                          \tag{1}
$$
则全部排名同时满足
$$
       \boxed{\quad 1-\lambda_{j+1}(v)
                \ \ge\ \frac d4\min\{a,1-\lambda_j(k)\}
                                  \qquad (j\ge1).\quad}           \tag{2}
$$
若 $\alpha_i(h)=D_h\log\lambda_i(v)$，则
$$
       \boxed{\qquad
          \sum_{i\le n}\alpha_i(h)\le
               1+\frac4{ad}\sum_{2\le i\le n}(1-\lambda_i(v)).
            \qquad}                                                \tag{3}
$$
式 (3) 用正根单纯性，见 01 [有限能量测度 (1)](../../20261211-c4-01-dilation-order/terminal/measure.md)。$k=0$ 时按倒根全补零读。

## 同时改两个对角块

用 01 的自伴 Hilbert–Schmidt 算子 $T$ 和列向量 $b$，坐标分成 $h,k$ 两组。单窗时加空组。令
$$
       U=T-bb^*,\qquad V=U_{hh}\oplus U_{kk},\qquad
       A=I-U_{hh},\qquad E=I-U_{kk}.
$$
符号取负，因为以 $H_m=-D_m M$ 记正弦标，$B=M+H_m$。按带标式 (1)，
$$
 \begin{aligned}
      B(v)&=e^{\|b\|^2}\det{}_2(I-U),\\
      B(sh)&=e^{s\|b_h\|^2}\det{}_2(I-s U_{hh}),\qquad
      B(k)=e^{\|b_k\|^2}\det{}_2(I-U_{kk}).
 \end{aligned}                                                     \tag{4}
$$
因此 $U\preceq T\preceq I$，(1) 使 $I-U$ 及两个对角块正定可逆。$A\succeq aI/(1+a)$，否则会在 $[1,1+a]$ 有零点。又 $E\succeq I-T_{kk}$。

令 $C=A^{-1/2}U_{hk}E^{-1/2}$。指数项完全抵消，
$$
        d\le \frac{B(v)}{B(h)B(k)}
            =\det(I-C^*C)\le1-\|C\|^2 .
$$
有限截断时正则化的一次项也抵消，按两组分别取有限投影，由 Hilbert–Schmidt 收敛和两逆有界即得无限维等式。因此
$$
      I-T+bb^*=I-U
       \ \succeq\ \frac d2 (A\oplus E)
       \ \succeq\ \frac d4 \big(aI_h\oplus(I-T_{kk})\big).        \tag{5}
$$
在 $b^\perp$ 并去掉外块前 $j-1$ 个方向，极小极大给 (2)。未动外块的剂量。尤其没有用外块任一给定近根以外的余量。

在 $T$ 前 $n$ 个正特征方向张成的空间内，取与 $b$ 正交的 $n-1$ 个正交单位向量，再补一枚单位向量。前者的 $I-T$ 迹至多是该空间上最大的 $n-1$ 个值之和，后者的内块投影平方至多一。由 (5) 得 (3)，因为 $\alpha_i(h)$ 等于原第 $i$ 个特征向量的内块投影平方，见交互 (6) 之后。

以上可以先取光滑体窗和标。一般情形将面积标以薄平板逼近，二次均值传递见 09 内外耦合 (4) 之后。体窗也按二次均值逼近，齐次调整使 $F(v)=1$。每行 (1) 的严格正性在紧区间传到逼近，$d$ 先略减后恢复。固定排名及单根导数由局部一致整函数收敛传回，故不需要支撑或密度的一致上盖。
